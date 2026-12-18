# Supermium 150 + XpVless: GitHub Actions

Приватный репозиторий сборочного комплекта неофициального порта Supermium 150.0.7871.289 R3.50.

**Браузер ещё не собран. Компиляция и запуск в Windows XP пока не проверены.**

Исходный комплект находится в `supermium-xpvless-source-overlay.zip`, SHA-256 — в одноимённом `.sha256`. `unpack.py` проверяет хеш и распаковывает его; после распаковки доступны `supermium-xpvless/xpvless/ACTIONS.md` (инструкция), `README.md` (изменения), `lock.json` (версии), `validation.json` (проверки), полный сводный патч и отдельные изменённые файлы. Комплект содержит лицензии и происхождение Chromium/Supermium/PDFium. Исходники Windows XP, параметры VPN и бинарные helper DLL в него не входят.

## Проверки и полная сборка

- **Source and build-tool checks** автоматически выполняется при push/PR на стандартных Linux/Windows runners. Проверяет архив, 30 тестов инструментов и исходные SHA-256.
- **Build Supermium 150 for XP x86** запускается вручную. Нужен отдельный Windows x64 runner с VS 2026, 32+ ГБ RAM и 200+ ГБ свободного диска. Стандартной GitHub VM с 14 ГБ диска недостаточно.

Для собственного runner добавить label `xpvless-build` и оставить `runner_labels` равным `["self-hosted","Windows","X64","xpvless-build"]`. Для GitHub larger runner указать его реальный label в JSON-массиве. Larger runners доступны организациям на Team/Enterprise Cloud и тарифицируются; этот workflow не создаёт платных ресурсов. В аккаунте с одними стандартными runners полная сборка пока невозможна.

После успешной компиляции и двух C++-наборов (минимум 5 тестов каждый без ошибок/пропусков) появляется artifact **Supermium-150-XpVless-x86-XP-untested-…**. Внутри — собственный chrome.exe/chrome.dll, ресурсы, проверенные DLL совместимости, уведомления и SHA-256 manifest. Логи и XML тестов сохраняются отдельным artifact даже при ошибке; хранение — 7 дней.

Это не подтверждение совместимости с XP. Для работы нужен настроенный системный клиент xp-vless-system с SOCKS5 127.0.0.1:10808. HTTPS/HTTP2/WSS используют браузерную проверку сертификатов; HTTP3/UDP для этого TCP-пути отключены.

## Обновление исходников

На Mac исходный рабочий форк находится отдельно. После изменений обновить архив и его SHA-256 в этом репозитории. Изменения корневых `.github/workflows` применяются непосредственно; workflows внутри архива относятся к варианту публикации распакованного дерева и здесь не запускаются.

```sh
python3 unpack.py
python3 -m unittest discover -s supermium-xpvless/xpvless/tests -v
python3 supermium-xpvless/xpvless/ci.py --validate-only
```

[Характеристики стандартных runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) · [Larger runners](https://docs.github.com/en/actions/concepts/runners/larger-runners).
