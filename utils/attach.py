import allure
from allure_commons.types import AttachmentType


# Делает скриншот текущей страницы браузера
# и прикрепляет его к отчёту Allure в формате PNG.
def add_screenshot(driver):
    png = driver.get_screenshot_as_png()
    allure.attach(body=png, name='screenshot', attachment_type=AttachmentType.PNG, extension='.png')


# Получает логи браузера (например, ошибки JavaScript в Console)
# и прикрепляет их к отчёту Allure в текстовом формате.
def add_console_logs(driver):
    log = "".join(f'{text}\n' for text in driver.execute("getLog", {'type': 'browser'})['value'])
    allure.attach(log, 'browser_logs', AttachmentType.TEXT, '.log')


# Получает HTML-код текущей открытой страницы
# и прикрепляет его к отчёту Allure.
# Может помочь при анализе состояния страницы во время ошибки.
def add_page_source(driver):
    html = driver.page_source
    allure.attach(html, 'page_source', AttachmentType.HTML, '.html')


# Формирует HTML-файл со ссылкой на видеозапись сессии Selenoid
# и прикрепляет этот файл к отчёту Allure.
# Позволяет открыть и просмотреть запись выполнения теста.
def add_video(driver):
    video_url = "https://selenoid.qa.guru/video/" + driver.session_id + ".mp4"
    html = "<html><body><video width='100%' height='100%' controls autoplay><source src='" \
           + video_url \
           + "' type='video/mp4'></video></body></html>"
    allure.attach(html, 'video_' + driver.session_id, AttachmentType.HTML, '.html')