-- Create the file count history table
CREATE TABLE IF NOT EXISTS python_learning.file_counter_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    run_date DATETIME NOT NULL,
    extension VARCHAR(255),
    file_count INT NOT NULL
);

-- Create the analysis table
CREATE TABLE IF NOT EXISTS python_learning.file_counter_analysis (
    statistic VARCHAR(50) NOT NULL,
    detail VARCHAR(255) NOT NULL,
    file_count INT NOT NULL,
    updated_at DATETIME NOT NULL,
    PRIMARY KEY (statistic, detail)
);