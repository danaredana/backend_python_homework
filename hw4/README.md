# Домашняя работа 4. Flask

Сервер возвращает приветствие на `/`, сведения об авторе на `/author` и сумму двух целых чисел на `/sum?a=1&b=2`.

Команды выполняются из корня репозитория.

## Windows

Установка зависимостей и запуск в PowerShell или UCRT64:

```powershell
python -m venv .venv
./.venv/Scripts/python.exe -m pip install -r hw4/requirements.txt
./.venv/Scripts/python.exe -m hw4.server
```

Сервер по умолчанию доступен на `http://127.0.0.1:5000`. Порт задаётся в `hw4/.env`.

Запуск тестов:

```powershell
./.venv/Scripts/python.exe -m pytest hw4
```

## GNU Make

В Linux, WSL и macOS Make использует `python3` и окружение `hw4/.venv`. В Windows используется `.venv` в корне репозитория.

```sh
make -C hw4 install_requirements
make -C hw4 run
make -C hw4 test
```

## Установка в Ubuntu / WSL

```bash
sudo apt install make python3 python3-venv
python3 -m venv hw4/.venv
make -C hw4 install_requirements
make -C hw4 run
make -C hw4 test
```
