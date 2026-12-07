import os.path

import allure
from playwright.sync_api import sync_playwright
from pyjavaproperties import Properties
import pytest

class BaseTest:
    @pytest.fixture(autouse=True)
    def pre_condition(self,request):
        print("\n Pre-Condition")

        self.test_name=request.node.name
        print("Started Executing the test")

        generics_path=os.path.dirname(__file__)
        self.framework_path=generics_path+"/.."

        self.video_path=self.framework_path+"/videos/"
        print("Video Path", self.video_path)

        config_path=self.framework_path+"/config.properties"
        print("Reading Config Properties file", config_path)
        p=Properties()
        p.load(open(config_path))
        run_local = p["RUN_LOCAL"]
        self.video = p["VIDEO"]
        browser = p["BROWSER"]
        app_url = p["APP_URL"]
        nto = p["NTO"]
        ato = p["ATO"]

        print("Start the Playwright")
        self.playwright = sync_playwright().start()

        if run_local.lower()=="yes":
            print("Executing the script in local")
            if browser=="Chromium":
                print("Open in Chrome browser")
                self.browser=self.playwright.chromium.launch(headless=False,slow_mo=1000)
            elif browser=="firefox":
                print("Open in Firefox browser")
                self.browser=self.playwright.firefox.launch(headless=False,slow_mo=1000)
            else:
                print("No browser is selected")

        if self.video.lower()=="yes":
            self.context=self.browser.new_context(record_video_dir=self.video_path,
                    viewport={"width": 1920, "height": 1080},
                    record_video_size={"width": 1920, "height": 1080})

        else:
            self.context = self.browser.new_context()

        print("Go to the Page")
        self.page=self.context.new_page()

        print("set navigation timeout", nto, 'ms')
        self.page.set_default_navigation_timeout(float(nto))

        print("Set Application timeout", ato, 'ms')
        self.page.set_default_timeout(float(ato))

        print("App url", app_url)
        self.page.on("load", lambda: self.page.evaluate("document.body.style.zoom='85%'"))
        self.page.goto(app_url)

    @pytest.fixture(autouse=True)
    def post_condition(self,request):
        yield
        print("\n Post condition")

        if hasattr(request.node, "call") and request.node.call.failed:
            print("Test is failed and taking screenshots")

            screenshots_dir = os.path.join(self.framework_path, "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)

            # Sanitize test name — Windows does not allow : / \ in file names
            safe_test_name = self.test_name.replace("::", "__").replace(":", "_").replace("/", "_").replace("\\",
                                                                                                            "_")

            screenshot_path = os.path.join(screenshots_dir, f"{safe_test_name}.png")
            self.page.screenshot(path=screenshot_path)
            print(f"Screenshot saved to: {screenshot_path}")

            with open(screenshot_path, "rb") as f:
                allure.attach(f.read(), name=safe_test_name,
                              attachment_type=allure.attachment_type.PNG)
        else:
            print("Test is passed and Not Taking screenshots")
        print("Close the page")
        self.page.close()

        # if self.video.lower()=="Yes":
        #     print("saving video:{self.test_name}.webm")
        #     video_file = f"{self.video_path}{self.test_name}.webm"
        #     self.page.video.save_as(video_file)
        # self.page.video.delete()

        print("close the browser")
        self.browser.close()

        print("stop the playwright")
        self.playwright.stop()











