# Import each domain's ModelAdmin so Django's admin autodiscovery registers them.
from .student.admin import StudentAdmin  # noqa: F401
from .teacher.admin import TeacherAdmin  # noqa: F401
