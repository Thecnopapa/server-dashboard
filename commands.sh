source $PROJECT_PATH/.secure/server_details.sh



start() {
    python main.py "$@"
}
