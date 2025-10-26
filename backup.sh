#!/bin/bash

# Backup script for the paper analysis tool

# Configuration
BACKUP_DIR="/app/backups"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_FILE="$BACKUP_DIR/backup_$TIMESTAMP.tar.gz"
RETENTION_DAYS=7

# Create backup directory if it doesn't exist
mkdir -p "$BACKUP_DIR"

# Directories to back up
DIRECTORIES_TO_BACKUP="data meta index sessions logs"

# Create the backup
tar -czf "$BACKUP_FILE" $DIRECTORIES_TO_BACKUP

# Clean up old backups
find "$BACKUP_DIR" -type f -name "backup_*.tar.gz" -mtime +$RETENTION_DAYS -delete

echo "Backup created: $BACKUP_FILE"
