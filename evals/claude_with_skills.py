"""Claude Code for Harbor's simulated-user mode, with the injected skills installed.

Harbor 0.27.0 copies --skill folders into Claude Code's config only when it starts Claude
Code itself. Behind the ACP bridge that step is missing, so the agent would silently run
without the skills. The copy goes to the target agent's own config, not to /app or
~/.claude, because the simulated person must not see the skills.
"""
import shlex

from harbor.agents.installed.claude_code import ClaudeCode


class ClaudeCodeWithSkills(ClaudeCode):
    async def acp_install(self, environment):
        await super().acp_install(environment)
        if not self.skills_dir:
            return
        target = shlex.quote((self.environment_logs_dir / "sessions" / "skills").as_posix())
        source = shlex.quote(self.skills_dir)
        # No "|| true": a run without its skills must fail, not pass as a with-skill run.
        await self.exec_as_agent(
            environment,
            command=f"set -e; mkdir -p {target}; cp -r {source}/. {target}/; ls {target}/*/SKILL.md",
        )
