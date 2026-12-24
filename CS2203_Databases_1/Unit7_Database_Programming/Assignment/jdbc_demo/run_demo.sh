#!/usr/bin/env bash
# Downloads the MariaDB JDBC driver (checksum-verified) and runs the demo against the cs2203db container.
set -e; cd "$(dirname "$0")"; J=mariadb-java-client-3.4.1.jar
[ -f $J ] || curl -sLO https://repo1.maven.org/maven2/org/mariadb/jdbc/mariadb-java-client/3.4.1/$J
echo "7599bff3a38ae943d8e055848b3fe943772b12c9  $J" | sha1sum -c --quiet
docker exec cs2203db mariadb -uroot -ppw -e "CREATE DATABASE IF NOT EXISTS u7_market"
java -cp $J MarketplaceDemo.java
