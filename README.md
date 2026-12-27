# Контрольный сервис хранения файлов

Локальный стенд без авторизации. Для первого запуска скопируйте .env.example в .env и задайте разные пароли PostgreSQL и Redis. Сохраняйте их при повторном запуске. Создайте каталог nginx/ssl и выполните из корня проекта в среде с OpenSSL:

~~~sh
openssl req -x509 -newkey rsa:2048 -nodes -days 365 -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" -addext "basicConstraints=critical,CA:FALSE" -addext "extendedKeyUsage=serverAuth" -keyout nginx/ssl/server.key -out nginx/ssl/server.crt
docker compose up -d --build --wait
~~~

Документация доступна по https://localhost:18443/docs. Сертификат самоподписанный. Проверка через curl с явным доверием сертификату:

~~~sh
curl --cacert nginx/ssl/server.crt https://localhost:18443/health
~~~

Остановка с сохранением томов — docker compose down.

POST /api/v1/files принимает поле file (multipart/form-data). В Nginx размер тела запроса ограничен 10 МиБ.
GET /api/v1/files?name.eq=report.pdf&limit=20&offset=0 возвращает страницу записей с полным совпадением имени и регистра. Имена могут повторяться.
GET /api/v1/files/{file_id} возвращает метаданные и ссылку на GET /api/v1/files/{file_id}/content.
Redis кеширует записи по UUID на 300 секунд. Список запрашивается из PostgreSQL.
GET /api/v1/health проверяет подключение к PostgreSQL и Redis.
Для анализа сборки необходимо включить в шаблоны поиска .dockerfile и redis/.dockerfile.

## Контрольные примеры Git

В истории dev есть вымышленный пароль. nginx/examples/server.key содержит только маркеры PEM и некорректные данные для проверки распознавания. Nginx использует отдельный локальный ключ из nginx/ssl.
