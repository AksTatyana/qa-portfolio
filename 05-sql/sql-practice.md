\# SQL Practice



\## 1. SELECT — выбрать данные



SELECT \* FROM movies;   выбираем все данные из таблицы movies, строки и столбцы







\## 2. WHERE — фильтр



SELECT title, rating FROM movies WHERE rating > 8;  Из таблицы movies выбираем 2 колонки title, rating где рейтинг больше 8







\## 3. ORDER BY — сортировка



SELECT title, rating FROM movies ORDER BY rating DESC; Из таблицы movies выбираем 2 колонки title, rating Далее сортируем по убыванию сортировка происходит по колонке рейтинг





\## 4. JOIN — связать таблицы



SELECT students.name, grades.grade

FROM students

JOIN grades ON students.id = grades.student\_id;

Выбираем таблица студенты, колонка имена, и таблица оценки, колонка оценка. Связываем две таблицы студенты и оценки, колонка id таблицы студенты = колонка student\_id таблицы оценки. Показывает только тех, у кого есть оценки.





\## 5. LEFT JOIN — все из левой таблицы



SELECT students.name, grades.grade

FROM students

LEFT JOIN grades ON students.id = grades.student\_id;

Вcе тоже самое как в join только показывает всех, даже у кого оценок нет, там будет значение =NULL







