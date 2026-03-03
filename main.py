from academic_management import AcademicManagementSystem

# Create object and pass directory path
system = AcademicManagementSystem("student_data")

# Store at least two student records
system.store_student_info("L5NITB001", "IGIRANEZA Bonheur", "L5 NITB")
system.store_student_info("L5NITB002", "UWIMANA Alice", "L5 NITB")

# Display all stored records
system.read_student_info()