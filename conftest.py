import os
import shutil
import subprocess
from pathlib import Path

import pytest

from pages.login_page import LoginPage
from dotenv import load_dotenv

load_dotenv()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()
    setattr(item, result.when, result)


def pytest_sessionfinish(session, exitstatus):
    project_root = Path(session.config.rootpath)
    results_dir = project_root / "allure-data"
    if not results_dir.exists() or not any(results_dir.glob("*-result.json")):
        return

    local_allure_cli = (
        project_root / "node_modules" / "allure-commandline" / "bin" / "allure"
    )
    node_command = shutil.which("node")
    allure_command = shutil.which("allure")
    if local_allure_cli.exists() and node_command:
        command = [node_command, str(local_allure_cli)]
    elif allure_command:
        command = [allure_command]
    else:
        print(
            "ERROR: Allure CLI is required. Install project dependencies with "
            "`npm install` or install Allure Commandline."
        )
        session.exitstatus = pytest.ExitCode.USAGE_ERROR
        return

    report_dir = project_root / "allure-results"
    result = subprocess.run(
        command
        + [
            "generate",
            str(results_dir),
            "--clean",
            "--output",
            str(report_dir),
        ],
        cwd=project_root,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        print(f"ERROR: Allure report generation failed:\n{result.stderr}")
        session.exitstatus = pytest.ExitCode.TESTS_FAILED
        return

    print(f"Allure HTML report generated at: {report_dir}")

@pytest.fixture
def logged_in_page(request):
    page = request.instance.page

    loginpage = LoginPage(page)
    loginpage.set_username(os.getenv("UI_USERNAME"))
    loginpage.set_password(os.getenv("UI_PASSWORD"))
    loginpage.click_loginbtn()

    # homepage=HomePage(page)
    # homepage.click_left_nav_btn()
    # homepage.click_logout_btn()

    yield page
