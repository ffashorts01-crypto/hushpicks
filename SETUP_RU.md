# Автопубликация статей HushPicks (GitHub Actions + Qwen)

**Что делает:** по расписанию (ежедневно 07:00 UTC) workflow `article` берёт следующую тему из `pipeline/queue.json`, пишет статью через Qwen
(DashScope intl, `qwen3.7-plus`) строго по проверенным фактам из `src/data/facts/*.json`, прогоняет проверки, собирает сайт, коммитит,
деплоит в Cloudflare Pages (`hushpicks`, ветка main), пингует IndexNow и проверяет, что страница отдаёт 200.

## Защиты (статья не публикуется, если что-то не прошло)
1. Любое число в абзаце должно быть в факте, на который абзац ссылается маркером `[[платформа.факт]]` (иначе — «число не из фактов»).
2. ≥70% абзацев с маркерами; несуществующие маркеры, чужие платформы, внешние ссылки, HTML — отказ.
3. Запрещённые фразы: «мы тестировали/пользовались», «100% безопасно», эксплицитная лексика, несовершеннолетние и т.п.
4. Второй проход LLM-аудитором: каждый абзац сверяется с цитируемыми фактами; до 3 автоматических исправлений.
5. `npm run build` со всеми проверками сайта (title ≤60, description ≤155, битые ссылки, rel="sponsored nofollow", один h1, уникальные title/description).
6. Не прошла тема 3 раза — пропускается (причина в `pipeline/state.json`), workflow идёт дальше со следующей темой в следующий раз.
Партнёрские ссылки — только кнопки `/go/<id>/` из `src/data/affiliates.json` (LLM ссылок не пишет).

## Бюджет
Цена ~$0.01–0.03 за статью (qwen3.7-plus: $0.40 / $1.60 за 1M токенов вх/исх). Жёсткий лимит на запуск — `LLM_RUN_BUDGET_USD` (по умолчанию $0.5). 1 статья в день ≈ $0.6–0.9/мес.

## Одноразовая настройка (делает Михаил, ~3 минуты)
1. На GitHub создать **пустой приватный** репозиторий `hushpicks` (без README/.gitignore).
2. Создать fine-grained token (Settings → Developer settings → Fine-grained tokens), доступ **только к репозиторию hushpicks**, права:
   Contents: Read and write · Secrets: Read and write · Workflows: Read and write · Actions: Read and write · Metadata: Read.
   (Или отредактировать существующий токен — добавить репозиторий hushpicks и эти права.)
3. Передать токен боту (через защищённую форму). Бот выполнит `python3 tools/gh_setup.py <owner>/hushpicks`: запишет секреты
   `DASHSCOPE_API_KEY`, `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` и запушит код.
4. Actions → `article` → Run workflow (проверка). Дальше всё по расписанию.

## Управление
- Остановить: Actions → `article` → Disable workflow. Пропустить тему — убрать её из `pipeline/queue.json`.
- Добавить темы: дописать в `tools/build_queue.py` и запустить `python3 tools/build_queue.py` (темам нужны факты платформ в `src/data/facts`; новые факты — через `tools/build_data.py`).
- Тема вручную: Run workflow → поле `topic` (например `reviews/nomi`).
- Если Qwen блокирует запрос своим фильтром контента (`data_inspection_failed`), тема пропускается и попадает в `state.json`.
