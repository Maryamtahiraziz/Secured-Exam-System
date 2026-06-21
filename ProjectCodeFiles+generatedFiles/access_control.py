def has_permission(role, action):

    permissions = {

        "admin": [
            "create_user",
            "delete_user",
            "view_logs",
            "upload_paper",
            "download_paper"
        ],

        "teacher": [
            "upload_paper",
            "sign_paper"
        ],

        "student": [
            "download_paper"
        ]
    }

    return action in permissions.get(role, [])