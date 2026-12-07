import base64
import json
from pathlib import Path
import shutil
import socket
import subprocess
import time
import urllib.error
import urllib.request


class Chromium:
    def __enter__(self):
        driver = shutil.which('chromedriver')
        browser = shutil.which('chromium') or shutil.which('chromium-browser')
        if not driver or not browser:
            raise RuntimeError('Chromium et ChromeDriver doivent être disponibles dans le PATH.')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        self.endpoint = f'http://127.0.0.1:{port}'
        self.driver = subprocess.Popen([driver, f'--port={port}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        capabilities = {
            'browserName': 'chrome',
            'goog:chromeOptions': {
                'binary': browser,
                'args': ['--headless=new', '--no-sandbox', '--disable-dev-shm-usage', '--window-size=1440,1000'],
            },
            'goog:loggingPrefs': {'browser': 'ALL'},
        }
        try:
            for _ in range(100):
                try:
                    self.request('/status')
                    break
                except OSError:
                    time.sleep(.05)
            self.session = '/session/' + self.request('/session', {
                'capabilities': {'alwaysMatch': capabilities},
            })['sessionId']
        except Exception:
            self.driver.terminate()
            self.driver.wait(timeout=5)
            raise
        return self

    def __exit__(self, *_):
        try:
            self.request(self.session, method='DELETE')
        finally:
            self.driver.terminate()
            self.driver.wait(timeout=5)

    def request(self, route, data=None, method=None):
        body = None if data is None else json.dumps(data).encode()
        req = urllib.request.Request(self.endpoint + route, body, {'Content-Type': 'application/json'}, method=method)
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.load(response)['value']
        except urllib.error.HTTPError as error:
            raise RuntimeError(json.load(error)['value']['message'].split('\n')[0]) from error

    def go(self, path):
        self.request(self.session + '/url', {'url': Path(path).as_uri()})

    def js(self, script, *args):
        return self.request(self.session + '/execute/sync', {'script': script, 'args': args})

    def check(self, script, *args):
        value = self.js(script, *args)
        assert value, f'Assertion échouée · {script} · {args!r}'
        return value

    def wait(self, script, *args):
        until = time.monotonic() + 8
        while time.monotonic() < until:
            value = self.js(script, *args)
            if value:
                return value
            time.sleep(.03)
        raise AssertionError(f'Condition non atteinte · {script} · {args!r}')

    def element(self, selector):
        element = self.request(self.session + '/element', {'using': 'css selector', 'value': selector})
        return element['element-6066-11e4-a52e-4f735466cecf']

    def click(self, selector):
        self.request(f'{self.session}/element/{self.element(selector)}/click', {})

    def open_file(self, selector, path):
        self.request(f'{self.session}/element/{self.element(selector)}/value', {'text': str(path)})

    def key(self, code):
        self.request(self.session + '/actions', {'actions': [{'type': 'key', 'id': 'keyboard', 'actions': [
            {'type': 'keyDown', 'value': code}, {'type': 'keyUp', 'value': code},
        ]}]})

    def cdp(self, command, **params):
        return self.request(self.session + '/goog/cdp/execute', {'cmd': command, 'params': params})

    def image(self, path):
        png = self.request(self.session + '/screenshot')
        path.write_bytes(base64.b64decode(png))

    def severe_errors(self):
        return [entry for entry in self.request(self.session + '/log', {'type': 'browser'}) if entry['level'] == 'SEVERE']
