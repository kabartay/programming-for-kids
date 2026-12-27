CREATE TABLE grades (grade INTEGER);
INSERT INTO grades VALUES (5), (4), (5), (3), (5);

SELECT COUNT(*) AS "Пятёрок"
FROM grades
WHERE grade = 5;
