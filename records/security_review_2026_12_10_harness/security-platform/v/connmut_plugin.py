"""pytest plugin: mutate canvas_security before the repo's connector tests run (MUT selects the mutation)."""
import os, asyncio
def pytest_configure(config):
    import canvas_security as cs
    mut = os.environ.get("MUT", "")
    if mut == "cleanup_wrong_name":            # cleanup removes an unrelated container; CLEANUP_FAILURE wrapping kept
        async def _cleanup(self, target):
            try:
                p = await asyncio.create_subprocess_exec(self.engine, "rm", "-f", "some-other-container",
                                                         stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
                await p.communicate()
            except Exception as exc:
                raise RuntimeError(f"CLEANUP_FAILURE: {exc}") from exc
        cs.ContainerizedScannerConnector._cleanup_container = _cleanup
    elif mut == "no_timeout_finding":          # timeout path records nothing
        orig = cs.ContainerizedScannerConnector.search
        async def search(self, targets):
            r = await orig(self, targets)
            r.findings = [f for f in r.findings if f.raw_output != "TIMEOUT"]
            return r
        cs.ContainerizedScannerConnector.search = search
    elif mut == "fix_fail_on_nonzero":         # a FIX for SP-02: a scanner that exits non-zero fails the scan
        async def search(self, targets):
            findings, ok = [], True
            for target in targets:
                self.policy.validate_target(target)
                proc = await asyncio.create_subprocess_exec(self.engine, "run", "--rm", "--network=none", self.image, target,
                                                            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE, start_new_session=True)
                try:
                    out, _ = await asyncio.wait_for(proc.communicate(), timeout=self.timeout_term)
                except asyncio.TimeoutError:
                    await self._terminate_process_group(proc); await self._cleanup_container(target)
                    findings.append(cs.Finding(id=f"canvas-scan-{target}", raw_output="TIMEOUT", target=target)); continue
                if proc.returncode != 0: ok = False
                findings.append(cs.Finding(id=f"canvas-scan-{target}", raw_output=out.decode("utf-8", "replace"), target=target))
            return cs.ScanResult(success=ok, failed=not ok, findings=findings)
        cs.ContainerizedScannerConnector.search = search
    elif mut == "enforce_allowlist":           # a FIX for SP-01
        orig = cs.ContainerizedScannerConnector.search
        async def search(self, targets):
            self.policy.validate_engine_and_image(self.engine, self.image)
            return await orig(self, targets)
        cs.ContainerizedScannerConnector.search = search
