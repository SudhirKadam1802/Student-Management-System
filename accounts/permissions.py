from django.contrib.auth.decorators import user_passes_test


def admin_required():

    return user_passes_test(

        lambda u:

        u.groups.filter(
            name="Admin"
        ).exists()

    )


def teacher_required():

    return user_passes_test(

        lambda u:

        u.groups.filter(
            name="Teacher"
        ).exists()

    )