import sys
from subprocess import call

FAIL_UNDER = "90"
COV = ["coverage"]
RUN = ["run", "--source=tox", "--branch", "-m"]
PYTEST = ["pytest", "-vv", "--color=yes", "--tb=long", "--timeout=60"]
REPORT = ["report", "--show-missing", "--skip-covered", f"--fail-under={FAIL_UNDER}"]

SKIPS = [
    "allowed_implicit_cli_envs",
    "build_wheel_in_non_base_pkg_env",
    "constrain_package_deps",
    "dependency_groups_include",
    "dependency_groups_multiple",
    "dependency_groups_single",
    "deps_remove_recreate",
    "env_log",
    "find_alias_on_path",
    "get_info_uses_hook_path",
    "ini_exhaustive_parallel_values",
    "install_command_no_packages",
    "install_pkg_via",
    "keyboard_interrupt",
    "legacy_cli_flags",
    "local_subprocess",
    "override_incorrect",
    "package_only",
    "package_pyproject",
    "parallel_inception",
    "parallel_interrupt",
    "pip_install_constraint_file_create_change",
    "pip_install_constraint_file_new",
    "pip_install_path",
    "pip_install_req_file_req_like",
    "pip_install_requirements_file_deps",
    "pip_pre",
    "pip_req_path",
    "pkg_dep_remove_recreate",
    "pkg_env_dep_remove_recreate",
    "plugin_hooks_and_order",
    "provision_interrupt_child",
    "provision_non_canonical_dep",
    "pyproject_deps_from_static",
    "pyproject_deps_static_with_dynamic",
    "pyproject_no_build_editable_fallback",
    "python_disable_hash_seed",
    "python_generate_hash_seed",
    "python_hash_seed_from_env_and_disable",
    "python_hash_seed_from_env_and_override",
    "python_keep_hash_seed",
    "python_set_hash_seed",
    "requirements_txt",
    "skip_develop_mode",
    "some_files_exist",
    "tox_install_pkg_sdist",
    "tox_install_pkg_wheel",
    "verbosity_guess_miss_match",
]

#: added in https://github.com/conda-forge/tox-feedstock/pull/185
SKIPS += ["load_dependency_many_extra"]

#: added in https://github.com/conda-forge/tox-feedstock/pull/203
SKIPS += [
    "dependency_groups_double_extras",
    "dependency_groups_duplicate_extras",
    "dependency_groups_extras",
    "dependency_groups_nested_extras",
]

SKIPS += [
    #: added in https://github.com/conda-forge/tox-feedstock/pull/209
    "python_hash_seed_via_section_substitution",
    "set_env_cross_section_override",
]


SKIPS += [
    #: added in https://github.com/conda-forge/tox-feedstock/pull/211
    "deps_only_no_extras",
    "deps_only_with_dependency_groups",
    "deps_only_with_deps",
    "deps_only_multiple_extras",
    "deps_only_with_extras",
    "deps_only_static",
]

SKIPS += [
    #: added in https://github.com/conda-forge/tox-feedstock/pull/213
    "empty_report",
    "parallel_general",
    "pylock_empty",
    "pylock_install",
    "pylock_no_reinstall_on_rerun",
]

SKIPS += [
    #: https://github.com/conda-forge/tox-feedstock/pull/216
    "exec_passes_stdin_through",
]

SKIPS += [
    #: https://github.com/conda-forge/tox-feedstock/pull/226
    "build_wheel_in_free_threaded_pkg_env",
]

SKIPS += [
    #: https://github.com/conda-forge/tox-feedstock/pull/228
    "manpage",
]

SKIPS += [
    #: https://github.com/conda-forge/tox-feedstock/pull/229
    "pip_resolution_env_var_change_reinstalls",
    "pip_non_resolution_env_var_change_no_reinstall",
]

SKIPS += [
    #: https://github.com/conda-forge/tox-feedstock/pull/285 
    "(provision_requirement_entry_cannot_change_lines and line-break)",
]

SKIPS += [
    #: hotfixed after https://github.com/conda-forge/tox-feedstock/pull/296
    "pip_seeder_debug_redacts_secret_env_vars",
]

SKIP_OR = " or ".join(SKIPS)
K = ["-k", f"not ({SKIP_OR})"]


if __name__ == "__main__":
    sys.exit(
        # run the tests
        call([*COV, *RUN, *PYTEST, *K])
        # maybe run coverage
        or call([*COV, *REPORT])
    )
