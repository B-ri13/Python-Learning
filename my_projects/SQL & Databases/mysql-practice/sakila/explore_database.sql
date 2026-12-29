-- Sakila Database
-- exploring tables and relationships

USE sakila;

-- Display all tables
SHOW TABLES FROM sakila;

-- Display the actor table structure
DESCRIBE sakila.actor;

-- Display all actors
SELECT * FROM sakila.actor;

-- Display actor and film the relationships
SELECT * FROM sakila.film_actor;

-- Display all files
SELECT * FROM sakila.film;

-- Display actors ranked by number of films
SELECT
    a.first_name,
    a.last_name,
    COUNT(f.title) AS num_films
FROM sakila.actor a
JOIN sakila.film_actor fa
    on a.actor_id = fa.actor_id
JOIN sakila.film f   
    ON fa.film_id = f.film_id
GROUP BY a.actor_id, a.first_name, a.last_name
ORDER BY num_films DESC;