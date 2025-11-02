# STATUS.yaml — текущий статус проекта / current project status

status_id: "0003"
as_of: "2025-11-02T00:00:00+05:00"

project_name: "Face Attendance"
maintainer: "@aksukhrob"

chapter: "A"
stage: "A1"
progress: 0.35           # 35% — подготовка платформы в процессе

done:
  - "Создан монорепозиторий (backend + frontend + docs + infra)"
  - "Настроен CI (GitHub Actions)"
  - "Созданы шаблоны PR, Issue и CODEOWNERS"
  - "README и CONTRIBUTING обновлены (RU/EN)"

next:
  - "Добавить SQLAlchemy и Qdrant инициализацию (A2)"
  - "Создать базовые API-заглушки /enroll, /verify, /attendance"
  - "Добавить ENVIRONMENT.md и ISSUE_LABELS.md"

evidence:
  - "CI успешно проходит при пуше в main"
  - "PR-шаблон корректно отображается в интерфейсе GitHub"
  - "Документы соответствуют стандарту SPMS"

decisions:
  - "✅ Монорепозиторий утверждён"
  - "✅ CI/CD — GitHub Actions"
  - "✅ Основной стек — Python + FastAPI + PostgreSQL + Qdrant"
  - "✅ Backend и frontend в одном репозитории"
  - "🕒 Sheets-интеграция — после B3"

open_questions:
  - "Рассмотреть выбор сервера для деплоя (локальный или облако)"
  - "Определить способ аутентификации студентов (возможно QR-код)"
  - "Решить, нужен ли Telegram-бот для уведомлений"
