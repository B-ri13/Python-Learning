-- SocialDB
-- Insert data into tables

USE SocialDB;


-- Insert users
INSERT INTO  SocialDB.Users (FirstName, LastName, Email)
VALUES
    ('Amanda', 'Miller', 'amanda@example.com'),
    ('Brian', 'Smith', 'brian@example.com'),
    ('Christina', 'Johnson', 'chris@example.com'),
    ('Darel', 'Dixon', 'deral@example.com');

-- Display all users
SELECT * FROM SocialDB.Users;


-- Insert images
INSERT INTO SocialDB.Images (ImageURL)
VALUES
    ('https://example.com/images/gaming.jpg'),
    ('https://example.com/images/coding.jpg'),
    ('https://example.com/images/3dprinting.jpg'),
    ('https://example.com/images/hunting.jpg');

-- Display all images
SELECT * FROM SocialDB.Images;


-- Insert posts
INSERT INTO SocialDB.Posts (UserId, PostText, ImageId)
VALUES
    (1, 'Having fun gaming today.', 1),
    (2, 'Learning Python and MySQL.', 2),
    (3, 'Finsihed my latest 3D print.', 3),
    (4, 'Great day out hunting', 4);

-- Display all posts
SELECT * FROM SocialDB.Posts;


-- Insert friendships
INSERT INTO SocialDB.Users_Friends (UserId_1, UserId_2)
VALUES
    (1, 2),
    (1, 3),
    (2, 3),
    (2, 4),
    (3, 4);

-- Display all friendships
SELECT * FROM SocialDB.Users_Friends;


-- Display user, posts, and iamges
SELECT
    u.FirstName,
    u.LastName,
    p.PostText,
    i.ImageURL
FROM SocialDB.Users u     
JOIN SocialDB.Posts p
    ON p.UserId = u.UserId
JOIN SocialDB.Images i   
    on p.imageId = i.ImageId;
    