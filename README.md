\# CI/CD Pipeline Demo



This project runs automated Playwright tests on GitHub Actions. The pipeline checks the code automatically, so problems show up before the app is released.



\## When the pipeline runs



\- Automatically, on every push to the main branch and every pull request.

\- Manually: go to the Actions tab, click CI Pipeline, then click Run workflow.



\## Manual run options



\- Which tests to run: all (every test) or smoke (only the quick critical tests).

\- Which environment to test: test or live. The chosen environment is printed at the top of the Run tests log.



\## Pipeline steps



1\. Get the code from GitHub.

2\. Set up Python 3.12.

3\. Install the requirements listed in requirements.txt, including Playwright and the Chromium browser.

4\. Run the tests in parallel, using pytest with an HTML report.

5\. Save the HTML report as an artifact, even if tests fail.

6\. Save failure screenshots as an artifact, only when a test fails.



\## Where to find results



\- Open the Actions tab and click a run.

\- Click the test job, then Run tests for the detailed log.

\- Scroll to the Artifacts section at the bottom of the run to download html-report or failure-screenshots.



\## Test suites



Smoke tests are marked with @pytest.mark.smoke:

\- test\_homepage\_title

\- test\_valid\_login



\## Notifications



GitHub emails the repository owner when a run fails. This is set in GitHub under Settings, then Notifications, then Actions.



\## Known limitations



\- The tests use the same website for every environment. A separate live address will be added later.

\- There is no deployment step yet, so a red run does not block a release automatically. This will be added once the deployment target is known.

