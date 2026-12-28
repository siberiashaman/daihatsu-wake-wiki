# Daihatsu Wake Wiki (LA700S / LA710S)

Статическая база знаний на базе **MkDocs Material** с автоматической публикацией на GitHub Pages.

## Быстрый запуск на GitHub Pages

1. Создайте публичный репозиторий на GitHub (например, `daihatsu-wake-wiki`).
2. Распакуйте архив в локальную папку и выполните:
   ```bash
   git init -b main
   git add .
   git commit -m "init daihatsu wake wiki"
   git remote add origin https://github.com/USERNAME/daihatsu-wake-wiki.git
   git push -u origin main
   ```
3. Откройте вкладку **Actions** в репозитории и дождитесь завершения воркфлоу `Deploy MkDocs`.
4. Перейдите в **Settings → Pages**:
   - **Source:** `Deploy from a branch`
   - **Branch:** `gh-pages` / `/ (root)` → **Save**.

## Проверка артикулов против исходного дампа

Положите `clean_chat.txt` в корень проекта и запустите:
```bash
python scripts/verify_oem.py
```
