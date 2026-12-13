FROM composer:2 AS dependencies
WORKDIR /app/backend
COPY backend/composer.json backend/composer.lock backend/symfony.lock ./
RUN composer install --no-dev --no-interaction --no-scripts --no-autoloader --prefer-dist
COPY backend/ ./
RUN composer dump-autoload --no-dev --classmap-authoritative --no-interaction

FROM dunglas/frankenphp:1-php8.5
ENV APP_ENV=prod APP_DEBUG=0
WORKDIR /app/backend
RUN cp "$PHP_INI_DIR/php.ini-production" "$PHP_INI_DIR/php.ini"
COPY Caddyfile /etc/frankenphp/Caddyfile
COPY --from=dependencies /app/backend ./
COPY index.html /app/index.html
RUN mkdir -p var && chown www-data:www-data var
USER www-data
RUN php bin/console cache:warmup
