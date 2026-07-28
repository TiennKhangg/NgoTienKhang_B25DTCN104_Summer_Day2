def validate_student_info(email, phone):
    # Chuẩn hóa dữ liệu
    clean_email = email.strip().lower()
    clean_phone = phone.strip()
    is_email_valid = (
        "@" in clean_email
        and clean_email.count("@") == 1
        and (
            clean_email.endswith(".com")
            or clean_email.endswith(".edu.vn")
        )
    )
    is_phone_valid = (
        len(clean_phone) == 10
        and clean_phone.startswith("0")
        and clean_phone.isdigit()
    )

    return clean_email, is_email_valid, clean_phone, is_phone_valid

sample_email = "   NguyenVanA@Gmail.com  "
sample_phone = "0987654321"
c_email, email_ok, c_phone, phone_ok = validate_student_info(sample_email, sample_phone)

print(f"Email sau làm sạch: '{c_email}' -> Valid: {email_ok}")
print(f"SĐT sau làm sạch: '{c_phone}' -> Valid: {phone_ok}")