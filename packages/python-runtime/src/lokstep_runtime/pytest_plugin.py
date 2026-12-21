"""pytest plugin entry point (``pytest11: lokstep_runtime``).

pytest loads this module automatically wherever ``lokstep-runtime`` is installed, so it must stay
side-effect free. The guard and orchestrator bypass for test processes (design D11, §10) is added
with the startup orchestrator; until then this plugin registers nothing.
"""
