---

1) Стек и требования

Django + Django REST Framework

JWT: djangorestframework-simplejwt

БД: SQLite (можно Postgres, не обязательно)

Ответы в JSON

Все эндпоинты, кроме регистрации/логина, должны требовать JWT



---

2) Модели

User (кастомный или стандартный)

username

password

role (choices): ADMIN, TEACHER, STUDENT


Course

title (str)

description (text, optional)

teacher (FK -> User, role=TEACHER)

created_at



Lesson

course (FK -> Course)

title (str)

content (text)

created_at







---

3) JWT Auth

Сделать эндпоинты:

1. POST /api/auth/register/ — регистрация пользователя (роль по умолчанию STUDENT, но можно выбрать в запросе)


2. POST /api/auth/token/ — получение access/refresh


3. POST /api/auth/token/refresh/ — обновление access




---

4) Serializer требования (обязательно показать get_...)

CourseSerializer

поля: id, title, description, teacher, teacher_name, lessons_count, created_at

teacher_name — через SerializerMethodField (get_teacher_name)

lessons_count — через get_lessons_count


LessonSerializer

поля: id, course, title, content, short_content, created_at

short_content — через get_short_content (первые 30 символов + ... если длиннее)





---

5) RBAC (roles) + Custom Permissions

Сделать кастомные permissions:

Правила доступа

Course

ADMIN: может всё (CRUD)

TEACHER: может создавать курс, редактировать/удалять только свои курсы, смотреть все курсы

STUDENT: может только смотреть курсы (list/retrieve)


Lesson

ADMIN: всё

TEACHER: может CRUD только уроки своих курсов

STUDENT: только просмотр уроков (list/retrieve)


Требование:
Permissions должны быть кастомными классами, не только встроенные IsAuthenticated.


---

6) API эндпоинты

Course

GET /api/courses/ — список (всем авторизованным)

GET /api/courses/{id}/ — детали

POST /api/courses/ — ADMIN, TEACHER

PATCH /api/courses/{id}/ — ADMIN или TEACHER владелец

DELETE /api/courses/{id}/ — ADMIN или TEACHER владелец


Lesson

GET /api/lessons/ — список (фильтр по course_id через query param желателен)

GET /api/lessons/{id}/

POST /api/lessons/ — ADMIN или TEACHER (только свой курс)

PATCH /api/lessons/{id}/ — ADMIN или TEACHER (только свой курс)

DELETE /api/lessons/{id}/ — ADMIN или TEACHER (только свой курс)



---

7) Проверки (минимум)

1. Student не может создать/удалить курс и урок


2. Teacher не может редактировать/удалять чужой курс/урок


3. Teacher может создать урок только в своём курсе


4. SerializerMethodField возвращает корректно teacher_name, lessons_count, short_content
