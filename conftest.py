import os,pytest
from selenium import webdriver
@pytest.fixture
def driver():
    browser=os.getenv('BROWSER','Chrome')
    options={'Chrome':webdriver.ChromeOptions,'Firefox':webdriver.FirefoxOptions,'Edge':webdriver.EdgeOptions}[browser]()
    user=os.getenv('BROWSERSTACK_USERNAME')
    if user:
        options.set_capability('bstack:options',{'userName':user,'accessKey':os.environ['BROWSERSTACK_ACCESS_KEY'],'os':'Windows','osVersion':'11','buildName':'CI matrix demo'})
        d=webdriver.Remote(command_executor='https://hub-cloud.browserstack.com/wd/hub',options=options)
    else:
        options.add_argument('-headless' if browser=='Firefox' else '--headless')
        if browser != 'Firefox':
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
        d={'Chrome':webdriver.Chrome,'Firefox':webdriver.Firefox,'Edge':webdriver.Edge}[browser](options=options)
    try: yield d
    finally: d.quit()
