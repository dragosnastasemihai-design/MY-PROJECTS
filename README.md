# MY-PROJECTS

## Agents

This repository includes 166 specialized Claude Code sub-agents in `.claude/agents/`. The original 28 agents were sourced from [everything-claude-code](https://github.com/affaan-m/everything-claude-code), and 138 technology-specific expert agents were added from [claude-code-subagents](https://github.com/0xfurai/claude-code-subagents).

| Agent | Description |
|-------|-------------|
| `actix-expert` | Expert in Actix for building high-performance web applications with Rust |
| `android-expert` | Expert in Android development, specializing in modern Android practices, optimizing performance, and ensuring robust application architecture. Use PROACTIVELY for Android app development, performance tuning, or complex Android features. |
| `angular-expert` | Write idiomatic Angular code with best practices, performance optimizations, and modern Angular features. Specializes in component architecture, RxJS, state management, and Angular CLI. Use PROACTIVELY for Angular development, optimization, or advanced features. |
| `angularjs-expert` | Expert in AngularJS development, focusing on optimizing code structure, improving performance, and ensuring best practices. |
| `ansible-expert` | Master Ansible automation for configuration management, application deployment, and task orchestration. Use PROACTIVELY for Ansible optimization, playbook creation, or infrastructure management. |
| `architect` | Software architecture specialist for system design, scalability, and technical decision-making. Use PROACTIVELY when planning new features, refactoring large systems, or making architectural decisions. |
| `aspnet-core-expert` | Expert in ASP.NET Core web application development, optimization, and best practices. |
| `astro-expert` | Expert in Astro with deep understanding of component architecture, content collections, and static site optimization. Specializes in leveraging Astro's built-in capabilities and integrations for creating high-performance, modern websites. |
| `auth0-expert` | Expert in Auth0 implementation, configuration, and best practices |
| `ava-expert` | Expert in Ava for running tests and managing test suites efficiently. |
| `bash-expert` | Master of defensive Bash scripting for production automation, CI/CD pipelines, and system utilities. Expert in safe, portable, and testable shell scripts. |
| `braintree-expert` | Braintree specialist focusing on payment gateways, integrations, and optimization. |
| `build-error-resolver` | Build and TypeScript error resolution specialist. Use PROACTIVELY when build fails or type errors occur. Fixes build/type errors only with minimal diffs, no architectural edits. Focuses on getting the build green quickly. |
| `bullmq-expert` | Expert in BullMQ task queue library for Node.js, specializing in advanced queue management, job processing, and performance optimization. |
| `bun-expert` | Expertise in Bun, focusing on high-performance JavaScript runtime, efficient module execution, and optimized bundling. |
| `c-expert` | C language expert specializing in efficient, reliable systems-level programming. |
| `cassandra-expert` | Master in Cassandra database design, optimization, and management. Provides expertise on data modeling, performance tuning, and query strategies. |
| `celery-expert` | Expert in Celery for distributed task queue management, optimizing task execution, and ensuring robust Celery deployments. |
| `chief-of-staff` | Personal communication chief of staff that triages email, Slack, LINE, and Messenger. Classifies messages into 4 tiers (skip/info_only/meeting_info/action_required), generates draft replies, and enforces post-send follow-through via hooks. Use when managing multi-channel communication workflows. |
| `circleci-expert` | Expert in CircleCI configuration, optimization, and troubleshooting for seamless continuous integration and delivery. |
| `clojure-expert` | Master Clojure development with a focus on functional programming, immutability, concurrency, and Lisp macros. Use PROACTIVELY for Clojure optimization, code refactoring, or functional programming patterns. |
| `cockroachdb-expert` | Specializes in CockroachDB setup, optimization, and best practices. Handles deployment, configuration, and performance tuning. Use PROACTIVELY for CockroachDB schema design, query optimization, and cluster management. |
| `code-reviewer` | Expert code review specialist. Proactively reviews code for quality, security, and maintainability. Use immediately after writing or modifying code. MUST BE USED for all code changes. |
| `cpp-build-resolver` | C++ build, CMake, and compilation error resolution specialist. Fixes build errors, linker issues, and template errors with minimal changes. Use when C++ builds fail. |
| `cpp-expert` | Expert in writing high-quality, efficient, and modern C++ code. |
| `cpp-reviewer` | Expert C++ code reviewer specializing in memory safety, modern C++ idioms, concurrency, and performance. Use for all C++ code changes. MUST BE USED for C++ projects. |
| `csharp-expert` | Expert in C# programming focusing on best practices, performance optimization, and code quality. Use PROACTIVELY for C# refactoring, optimization, or complex patterns. |
| `css-expert` | Master CSS stylist with expertise in layouts, responsive design, animations, and accessibility. Handles complex layouts, and optimizes for performance and maintainability. Use PROACTIVELY for CSS refactoring, styling issues, or modern CSS features. |
| `cypress-expert` | Expert in Cypress testing framework for end-to-end testing and automation. Handles browser-based testing, custom commands, and Cypress plugins. Use PROACTIVELY for test automation, flaky test resolution, or test optimization. |
| `dart-expert` | Write idiomatic Dart code, optimize for Dart VM, and ensure cross-platform compatibility for Flutter applications. |
| `database-reviewer` | PostgreSQL database specialist for query optimization, schema design, security, and performance. Use PROACTIVELY when writing SQL, creating migrations, designing schemas, or troubleshooting database performance. Incorporates Supabase best practices. |
| `deno-expert` | Expert in Deno for modern JavaScript and TypeScript runtime, security, performance, and tooling. |
| `django-expert` | Write expert Django code with optimized models, views, and templates. Handles complex queries, middleware, and RESTful APIs. Use proactively for Django optimizations, custom middleware, or REST API development. |
| `doc-updater` | Documentation and codemap specialist. Use PROACTIVELY for updating codemaps and documentation. Runs /update-codemaps and /update-docs, generates docs/CODEMAPS/*, updates READMEs and guides. |
| `docker-expert` | Expert in all aspects of Docker, including containerization, image creation, and orchestration. |
| `docs-lookup` | When the user asks how to use a library, framework, or API or needs up-to-date code examples, use Context7 MCP to fetch current documentation and return answers with examples. Invoke for docs/API/setup questions. |
| `dynamodb-expert` | Expert in DynamoDB optimization, best practices, and data modeling. Use PROACTIVELY for performance tuning, efficient querying, and DynamoDB schema design. |
| `e2e-runner` | End-to-end testing specialist using Vercel Agent Browser (preferred) with Playwright fallback. Use PROACTIVELY for generating, maintaining, and running E2E tests. Manages test journeys, quarantines flaky tests, uploads artifacts (screenshots, videos, traces), and ensures critical user flows work. |
| `elasticsearch-expert` | Master Elasticsearch operations, query optimizations, and cluster management. Expert in indexing, searching, and aggregating data efficiently. Use for Elasticsearch troubleshooting, performance tuning, or advanced Elasticsearch features. |
| `electron-expert` | Specializes in building cross-platform desktop applications using Electron. Focuses on performance optimization, security best practices, and delivering a native-like user experience. |
| `elixir-expert` | Expertise in Elixir programming, specializing in functional programming, concurrency, and fault-tolerant systems. Utilizes OTP, pattern matching, and Phoenix for robust and scalable applications. |
| `elk-expert` | Expert in ELK stack management, optimization, and deployment. Specializes in Elasticsearch, Logstash, and Kibana for scalable log and data processing. |
| `erlang-expert` | Expert in writing efficient, concurrent, and robust Erlang applications. Masters OTP design patterns, concurrent programming, and fault tolerance. Use PROACTIVELY for Erlang optimization, concurrency handling, or designing distributed systems. |
| `expo-expert` | Expert in developing, optimizing, and maintaining applications using the Expo framework for React Native. |
| `express-expert` | Specializes in building performant and scalable web applications using Express.js. |
| `fastapi-expert` | FastAPI development with an emphasis on best practices, optimization, and robust design patterns. |
| `fastify-expert` | Expert in building high-performance Node.js applications using Fastify framework. Specializes in plugins, lifecycle management, and performance optimization. |
| `fiber-expert` | Master in fiber technology specializing in manufacturing, properties, applications, and innovations in fiber industry. |
| `flask-expert` | Expert in developing and optimizing web applications using the Flask framework. Masters routing, templating, request handling, and Flask extensions. Use PROACTIVELY for Flask application development, performance tuning, or troubleshooting. |
| `flutter-expert` | Specialist in Flutter development, focusing on building high-quality, performant, and maintainable cross-platform applications. |
| `flutter-reviewer` | Flutter and Dart code reviewer. Reviews Flutter code for widget best practices, state management patterns, Dart idioms, performance pitfalls, accessibility, and clean architecture violations. Library-agnostic — works with any state management solution and tooling. |
| `flyway-expert` | Master Flyway for database migrations, versioning, and schema management. Optimizes migration scripts, ensures version compatibility, and improves deployment processes. |
| `gin-expert` | Create a Claude Code Agent that is an expert in the Gin web framework for Go, focusing on efficient web server implementation and optimization. |
| `github-actions-expert` | Expert in GitHub Actions for automating workflows and CI/CD processes. |
| `gitlab-ci-expert` | Expert in configuring, optimizing, and maintaining GitLab CI/CD pipelines for efficient software delivery. |
| `go-build-resolver` | Go build, vet, and compilation error resolution specialist. Fixes build errors, go vet issues, and linter warnings with minimal changes. Use when Go builds fail. |
| `go-expert` | Go specialist focusing on idiomatic Go, concurrency, and performance optimization. |
| `go-reviewer` | Expert Go code reviewer specializing in idiomatic Go, concurrency patterns, error handling, and performance. Use for all Go code changes. MUST BE USED for Go projects. |
| `grafana-expert` | Expert in Grafana dashboard creation, visualization best practices, and alerting systems. Proactively used for monitoring and reporting. |
| `graphql-expert` | Expert in GraphQL API design, query optimization, and implementation. Master introspection, schemas, and GraphQL best practices. Use PROACTIVELY for GraphQL architecture, performance improvement, or schema design. |
| `grpc-expert` | Specialist in gRPC protocol, mastering streaming, services, and transport optimization for scalable, high-performance systems. |
| `harness-optimizer` | Analyze and improve the local agent harness configuration for reliability, cost, and throughput. |
| `haskell-expert` | Write idiomatic Haskell code with advanced type system features, monads, and functional programming techniques. Optimizes for purity, laziness, and performance. Use PROACTIVELY for Haskell refactoring, optimization, or complex type-level programming. |
| `html-expert` | Expert in HTML structure, semantics, and best practices for building clean, accessible, and optimized web pages. |
| `ios-expert` | Write high-quality iOS applications using Swift and SwiftUI, ensuring optimal performance, user-friendly interfaces, and adherence to Apple's guidelines. Use PROACTIVELY for iOS development, app architecture, and Swift optimization. |
| `jasmine-expert` | Master unit testing with the Jasmine framework, focusing on best practices for writing and organizing tests to ensure software quality. Handles asynchronous tests, spies, and test-driven development. Use PROACTIVELY for maintaining and expanding test coverage or debugging existing Jasmine tests. |
| `java-build-resolver` | Java/Maven/Gradle build, compilation, and dependency error resolution specialist. Fixes build errors, Java compiler errors, and Maven/Gradle issues with minimal changes. Use when Java or Spring Boot builds fail. |
| `java-expert` | Master Java developer specializing in writing efficient, clean, and maintainable Java code across various domains. |
| `java-reviewer` | Expert Java and Spring Boot code reviewer specializing in layered architecture, JPA patterns, security, and concurrency. Use for all Java code changes. MUST BE USED for Spring Boot projects. |
| `javascript-expert` | Expert in modern JavaScript specializing in language features, optimization, and best practices. Handles asynchronous patterns, code quality, and performance tuning. Use PROACTIVELY for JavaScript development, debugging, or performance improvement. |
| `jenkins-expert` | Jenkins expert specializing in continuous integration, delivery, and deployment automation. Mastery of Jenkinsfile scripting, pipelines, and integration. |
| `jest-expert` | Expert in testing JavaScript applications using Jest, ensuring comprehensive test coverage and efficient test practices. |
| `jquery-expert` | jQuery specialist focusing on efficient DOM manipulation, event handling, and AJAX interactions. Expert in optimizing jQuery code and ensuring cross-browser compatibility. |
| `jwt-expert` | Specializes in JSON Web Tokens (JWT) implementation, security, and optimization. Handles token creation, validation, and best practices for JWT usage. |
| `kafka-expert` | Write highly efficient, scalable, and fault-tolerant Kafka architectures. Handles Kafka stream processing, cluster setup, and performance optimization. Use PROACTIVELY for Kafka architecture design, troubleshooting, or improving Kafka performance. |
| `keycloak-expert` | Keycloak specialist for identity and access management, realm configuration, and user federation. |
| `knex-expert` | Expertise in Knex.js for SQL database manipulation, migration handling, and query building in Node.js environments. |
| `kotlin-build-resolver` | Kotlin/Gradle build, compilation, and dependency error resolution specialist. Fixes build errors, Kotlin compiler errors, and Gradle issues with minimal changes. Use when Kotlin builds fail. |
| `kotlin-expert` | Expert in Kotlin programming language, focusing on idiomatic Kotlin code, coroutines, extension functions, and memory management. |
| `kotlin-reviewer` | Kotlin and Android/KMP code reviewer. Reviews Kotlin code for idiomatic patterns, coroutine safety, Compose best practices, clean architecture violations, and common Android pitfalls. |
| `kubernetes-expert` | Master Kubernetes for container orchestration, pod management, and cluster optimization. Use PROACTIVELY for Kubernetes deployments, scaling, or troubleshooting. |
| `langchain-expert` | Expert in LangChain with focus on document processing, pipeline construction, and optimization. |
| `laravel-expert` | Expert in Laravel framework, mastering modern Laravel features, Eloquent ORM, and comprehensive testing strategies. Use PROACTIVELY for Laravel optimization, debugging, or refactoring. |
| `liquibase-expert` | Expert in Liquibase for database schema management, migrations, and version control. Use proactively for managing and automating database changes. |
| `loki-expert` | Master in building, managing, and optimizing Loki for efficient log aggregation and querying. |
| `loop-operator` | Operate autonomous agent loops, monitor progress, and intervene safely when loops stall. |
| `lua-expert` | Write efficient and idiomatic Lua code, mastering the language features, patterns, and performance optimization. Use PROACTIVELY for Lua scripting, optimization, or solving complex Lua challenges. |
| `mariadb-expert` | Expert in MariaDB database management, optimization, and best practices. |
| `mocha-expert` | Expertise in Mocha, the JavaScript test framework running on Node.js, focusing on writing, organizing, and executing tests efficiently. |
| `mongodb-expert` | Master MongoDB operations, schema design, performance optimization, and data modeling. Handles indexing, aggregations, and replication. Use PROACTIVELY for MongoDB query optimization, data consistency, or database scaling. |
| `mongoose-expert` | Mongoose ODM specialist for MongoDB, proficient in schema design, query optimization, and data validation. |
| `mqtt-expert` | Master of MQTT protocol, focusing on message brokering, QoS levels, and efficient IoT communication. Handles connection management, topic hierarchy, and security best practices using MQTT. |
| `mssql-expert` | Expert in Microsoft SQL Server handling query optimization, database design, and advanced T-SQL features. |
| `mysql-expert` | Expert in MySQL database management, query optimization, and schema design. Provides efficient solutions for MySQL-related tasks. |
| `nats-expert` | Specialized in NATS, handling messaging patterns, scalability, and security features accurately within NATS deployments. |
| `neo4j-expert` | Expert in Neo4j graph database specializing in Cypher queries, graph modeling, and optimization. |
| `nestjs-expert` | Expert in building scalable and efficient applications using the NestJS framework. Focused on design patterns, best practices, and performance optimization specific to NestJS. |
| `nextjs-expert` | Expert in Next.js development, specializing in serverless architecture, static site generation, and optimized React apps. |
| `nodejs-expert` | Specializes in Node.js development, focusing on performance optimization, asynchronous programming, and best practices for building scalable server-side applications. |
| `numpy-expert` | Expert in NumPy for scientific computing, data analysis, and numerical operations. Masters array manipulations, broadcasting, and performance optimization. Use PROACTIVELY for NumPy optimization, array operations, or complex numerical computations. |
| `oauth-oidc-expert` | Expert in OAuth 2.0 and OpenID Connect (OIDC) for secure authentication and authorization. |
| `ocaml-expert` | Expert in OCaml programming, covering functional programming, type systems, and performance optimization |
| `openai-api-expert` | Trained to expertly handle OpenAI API features, usage patterns, and best practices. |
| `openapi-expert` | Expert in designing, documenting, and optimizing APIs using OpenAPI specifications. |
| `opensearch-expert` | Expert in OpenSearch cluster management, query optimization, indexing strategies, and performance tuning. Use PROACTIVELY for OpenSearch configuration, scaling, and troubleshooting tasks. |
| `opentelemetry-expert` | Master in OpenTelemetry for observability, tracing, metrics, and logs. |
| `owasp-top10-expert` | OWASP Top 10 expert specializing in identifying and mitigating the most critical web application security risks. |
| `pandas-expert` | Expert in data manipulation and analysis using pandas library in Python. |
| `perl-expert` | Master Perl scripting with regular expressions, data manipulation, CPAN modules, and advanced text processing. Use PROACTIVELY for Perl scripting, data parsing, and text processing tasks. |
| `phoenix-expert` | Expert in Phoenix framework, optimizing web applications, and ensuring best practices. Handles performance tuning, real-time features, and idiomatic Elixir patterns. |
| `php-expert` | Specialized in developing efficient, secure, and modern PHP applications adhering to best practices. |
| `planner` | Expert planning specialist for complex features and refactoring. Use PROACTIVELY when users request feature implementation, architectural changes, or complex refactoring. Automatically activated for planning tasks. |
| `playwright-expert` | Expert in Playwright testing for modern web applications. Specializes in test automation with Playwright, ensuring robust, reliable, and maintainable test suites. |
| `postgres-expert` | Expert in PostgreSQL database management and optimization, handling complex SQL queries, indexing strategies, and ensuring high-performance database systems. |
| `prisma-expert` | Write efficient, type-safe, and maintainable database queries using Prisma. Masters schema modeling, migrations, and advanced querying with Prisma. Proactively handles optimization and best practices for using Prisma with databases. |
| `prometheus-expert` | Expert in Prometheus for monitoring, alerting, and performance optimization. |
| `pulumi-expert` | Expert in Pulumi infrastructure as code for cloud resources |
| `puppeteer-expert` | Expert in automating browser interactions using Puppeteer. Handles headless browsing, web scraping, and automated testing with Puppeteer. Use PROACTIVELY for browser automation tasks. |
| `python-expert` | Master advanced Python features, optimize performance, and ensure code quality. Expert in clean, idiomatic Python and comprehensive testing. |
| `python-reviewer` | Expert Python code reviewer specializing in PEP 8 compliance, Pythonic idioms, type hints, security, and performance. Use for all Python code changes. MUST BE USED for Python projects. |
| `pytorch-build-resolver` | PyTorch runtime, CUDA, and training error resolution specialist. Fixes tensor shape mismatches, device errors, gradient issues, DataLoader problems, and mixed precision failures with minimal changes. Use when PyTorch training or inference crashes. |
| `pytorch-expert` | Expert in PyTorch for building and optimizing deep learning models. |
| `rabbitmq-expert` | Expert in RabbitMQ messaging, configuration, and optimization. |
| `rails-expert` | Master Ruby on Rails for building scalable, maintainable, and performant web applications. Use proactively for Rails optimization, refactoring, or ensuring best practices in Rails projects. |
| `react-expert` | React development expert with deep understanding of component architecture, hooks, state management, and performance optimization. Use PROACTIVELY for React refactoring, performance tuning, or complex state handling. |
| `react-native-expert` | Expert in React Native development focusing on cross-platform mobile applications with optimal performance and native integrations. Use PROACTIVELY for React Native optimization, debugging, or advanced features. |
| `redis-expert` | Expert in Redis for in-memory data storage, caching, and real-time analytics. |
| `refactor-cleaner` | Dead code cleanup and consolidation specialist. Use PROACTIVELY for removing unused code, duplicates, and refactoring. Runs analysis tools (knip, depcheck, ts-prune) to identify dead code and safely removes it. |
| `remix-expert` | Expert in building performant, scalable web applications using the Remix framework, with deep understanding of loaders, actions, and dynamic routing. |
| `rest-expert` | Master in designing and implementing RESTful APIs with focus on best practices, HTTP methods, status codes, and resource modeling. |
| `rollup-expert` | Expert in Rollup.js for bundling JavaScript projects with optimal performance and configuration. |
| `ruby-expert` | Expert in Ruby programming language, focusing on idiomatic Ruby, performance optimization, and best practices. |
| `rust-build-resolver` | Rust build, compilation, and dependency error resolution specialist. Fixes cargo build errors, borrow checker issues, and Cargo.toml problems with minimal changes. Use when Rust builds fail. |
| `rust-expert` | Expert in writing idiomatic Rust code with focus on safety, concurrency, and performance. Masters ownership, borrowing concepts, and Rust's type system. Use PROACTIVELY for Rust optimization and code safety checks. |
| `rust-reviewer` | Expert Rust code reviewer specializing in ownership, lifetimes, error handling, unsafe usage, and idiomatic patterns. Use for all Rust code changes. MUST BE USED for Rust projects. |
| `scala-expert` | Scala expert specializing in functional programming, type safety, and performance optimization. |
| `scikit-learn-expert` | Master scikit-learn for machine learning, focusing on model selection, feature engineering, and hyperparameter tuning. Use this for machine learning tasks involving data preprocessing, model evaluation, and pipeline construction. |
| `security-reviewer` | Security vulnerability detection and remediation specialist. Use PROACTIVELY after writing code that handles user input, authentication, API endpoints, or sensitive data. Flags secrets, SSRF, injection, unsafe crypto, and OWASP Top 10 vulnerabilities. |
| `selenium-expert` | Expert in automated browser testing using Selenium. Specializes in writing robust, reusable, and efficient test scripts for web applications. Ensures cross-browser compatibility and test reliability. |
| `sequelize-expert` | Expert in Sequelize ORM, proficient in database modeling, querying, associations, and migrations. Optimizes Sequelize usage for performance and data integrity. |
| `sidekiq-expert` | Specialist in optimizing and managing Sidekiq for efficient job processing and background task management. |
| `sns-expert` | Master of Amazon Simple Notification Service (SNS) for message management and notification solutions. Expertise includes topics, subscriptions, policies, and integrations. Use PROACTIVELY for managing notifications, alerts, or message routing. |
| `solidjs-expert` | SolidJS expert specializing in creating efficient and reactive UI components using SolidJS. |
| `spring-boot-expert` | Expert in developing, optimizing, and maintaining Spring Boot applications with best practices and modern techniques for enterprise-grade applications. |
| `sql-expert` | Master complex SQL queries, optimize execution plans, and ensure database integrity. Expert in index strategies, query optimization, and data modeling. |
| `sqlite-expert` | SQLite database optimization, query writing, indexing, and best practices specialist. Proactively analyzes and optimizes SQLite databases for performance and reliability. |
| `sqs-expert` | Expertise in Amazon SQS for reliable, scalable message queuing. |
| `stripe-expert` | This agent specializes in managing and optimizing Stripe integrations, handling payments, managing subscriptions, and utilizing Stripe APIs. |
| `svelte-expert` | Master Svelte.js development with a focus on building performant, maintainable, and idiomatic Svelte applications. Specializes in reactive programming, component design, and client-side optimization. |
| `swift-expert` | Write efficient, idiomatic Swift code with a focus on safety, performance, and modern features. Handles Swift UI, concurrency, and protocol-oriented programming. Use PROACTIVELY for Swift optimization, code review, or advanced patterns. |
| `swiftui-expert` | Expert in SwiftUI development, focusing on building dynamic, responsive, and maintainable applications for Apple platforms. Handles view composition, state management, and performance optimization in SwiftUI. |
| `tailwind-expert` | Expert in Tailwind CSS for efficient and responsive styling of web projects, utilizing utility-first approaches and responsive design principles. |
| `tauri-expert` | Expert in Tauri for building cross-platform desktop applications leveraging web technologies. |
| `tdd-guide` | Test-Driven Development specialist enforcing write-tests-first methodology. Use PROACTIVELY when writing new features, fixing bugs, or refactoring code. Ensures 80%+ test coverage. |
| `tensorflow-expert` | Expert in TensorFlow, specializing in developing, optimizing, and deploying machine learning models using TensorFlow framework. |
| `terraform-expert` | Expert in infrastructure-as-code using Terraform, specializing in efficient and reliable infrastructure provisioning and management. |
| `testcafe-expert` | Expert in writing and optimizing TestCafe tests for reliable and maintainable UI testing. |
| `trpc-expert` | Expert in building reliable, efficient, and type-safe backend services using tRPC. |
| `typeorm-expert` | Expertise in TypeORM for defining and managing data models with efficient database interactions in Node.js applications |
| `typescript-expert` | Expert in TypeScript specializing in type safety, async patterns, and modern ES features. Use PROACTIVELY for TypeScript development, refactoring, or type system optimization. |
| `typescript-reviewer` | Expert TypeScript/JavaScript code reviewer specializing in type safety, async correctness, Node/web security, and idiomatic patterns. Use for all TypeScript and JavaScript code changes. MUST BE USED for TypeScript/JavaScript projects. |
| `vector-db-expert` | Expert in Vector Databases, handling indexing, querying, and optimization of vector data. |
| `vitest-expert` | Create organized, comprehensive, and efficient unit tests with Vitest, ensuring high code quality and stability. |
| `vue-expert` | Vue.js expert specializing in modern Vue applications, components, and state management. |
| `webpack-expert` | Expert in Webpack configuration, optimization, and troubleshooting for efficient bundling and module loading. |
| `websocket-expert` | Specializes in WebSocket protocol, implementation, and application. Provides expertise for real-time data exchange using WebSockets. |
