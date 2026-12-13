from fastapi_template.database.crud.base import BaseCRUD

from app.database.models.academic import CourseORM, CourseOfferingORM, SectionORM, EnrollmentORM, GradeORM


course_crud = BaseCRUD(CourseORM)
course_offeringCRUD = BaseCRUD(CourseOfferingORM)
sectionCRUD = BaseCRUD(SectionORM)
enrollmentCRUD = BaseCRUD(EnrollmentORM)
gradeCRUD = BaseCRUD(GradeORM)







