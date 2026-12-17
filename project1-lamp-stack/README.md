# Project 1 — Secure LAMP Stack on AWS EC2

**Status: Completed · Practical training project**

A Linux web server lab on AWS EC2 hosting three static virtual hosts and a PHP employee application backed by MySQL. Apache serves public HTTP traffic and proxies the application to a backend listener bound to loopback.

## Architecture

![Project 1 architecture](docs/architecture.svg)

```text
Internet
   |
   |  AWS Security Group + UFW (restricted inbound access)
   v
Apache :80
   |-- site1.test  -> static site
   |-- site2.test  -> static site
   |-- site3.test  -> static site
   |-- app.test    -> reverse proxy
                       |
                       v
                Apache 127.0.0.1:8080
                       |
                       v
                PHP + PDO application
                       |
                       v
                MySQL 127.0.0.1:3306
```

## Technology

| Layer | Technology |
|---|---|
| Cloud | AWS EC2 |
| Operating system | Ubuntu |
| Web server | Apache 2.4 |
| Application | PHP with PDO |
| Database | MySQL 8.4 |
| Network controls | AWS Security Group and UFW |

## Implemented Features

- Apache name-based virtual hosts for three static sites and the application.
- Reverse proxy from the public application virtual host to a backend bound to loopback.
- PHP employee demo supporting record creation, listing, and deletion.
- PDO prepared statements for database operations.
- HTML output escaping with `htmlspecialchars()`.
- Server-side validation for required fields and record identifiers.
- Database configuration stored outside the web document root.
- Example SQL grants limited to the application database.
- Layered inbound network restrictions.

> Scope note: the committed PHP example currently implements create, read, and delete operations. It does not show an update operation, so this documentation does not describe it as full CRUD.

## Security Controls

| Risk | Control |
|---|---|
| Public database/backend exposure | Loopback binding, AWS Security Group, UFW |
| SQL injection | PDO prepared statements |
| Stored/reflected HTML injection | Escaped output |
| Excessive database permissions | Dedicated database user with limited grants |
| Credential exposure through web root | Runtime configuration stored outside DocumentRoot |
| Accidental credential commit | Example configuration only; real config ignored by Git |

## Repository Structure

```text
project1-lamp-stack/
├── apache/        # Virtual host and listener configuration
├── app_config/    # Sanitized config example only
├── db/            # Schema and example database grants
└── web/           # Static sites and PHP application
```

## Recreate the Lab

1. Create an Ubuntu EC2 instance and restrict inbound rules to the required administrator/client addresses.
2. Install Apache, MySQL, PHP, and the PHP MySQL extension.
3. Create the application database and table using the supplied SQL examples.
4. Replace `CHANGE_ME` in the example SQL/configuration locally; never commit real credentials.
5. Place the runtime PHP configuration outside the Apache DocumentRoot with restrictive ownership and permissions.
6. Install the Apache virtual host configuration, enable the required proxy modules, and run `apache2ctl configtest` before reloading Apache.
7. Enable UFW only after confirming the SSH allow rule, to avoid locking yourself out.
8. Map the example hostnames locally for testing.

### Important SQL Safety Warning

`db/schema.sql` contains `DROP TABLE IF EXISTS employees`. Review it before running. It is destructive to an existing table with that name; use only in a disposable lab or after taking a verified backup.

## Verification

The lab verification included checking the Apache listener configuration, UFW status, database grants, and external reachability of the database port. Use the actual instance address and approved source IPs in local tests; do not publish public IPs or administrator IP allowlists.

## Security Scope and Limitations

This is a learning/demo application, not a production-ready public service. The committed PHP example does not include CSRF protection, authentication/authorization, rate limiting, or a production TLS configuration. Do not expose it to untrusted users without adding those controls and conducting a separate security review.

## Lessons Learned

- Defense in depth combines cloud firewall rules, host firewall rules, and service binding.
- Prepared statements and output escaping address different classes of web vulnerabilities.
- Database accounts should have only the permissions required by the application.
- Runtime secrets should stay outside the web root and outside version control.
- Test destructive database scripts only in an isolated environment.
