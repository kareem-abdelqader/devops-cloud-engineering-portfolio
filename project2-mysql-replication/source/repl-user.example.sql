-- Run on the Source as a privileged MySQL administrator.
-- Replace the example private address and CHANGE_ME before use.
-- Never commit the real password or real host-specific configuration.

CREATE USER 'repl'@'10.0.0.20' IDENTIFIED BY 'CHANGE_ME';
GRANT REPLICATION SLAVE ON *.* TO 'repl'@'10.0.0.20';
SHOW GRANTS FOR 'repl'@'10.0.0.20';
