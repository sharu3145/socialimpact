def check_pm_scholarship(user):
    return user["income"] < 200000 and user["age"] < 25

def check_old_age_pension(user):
    return user["age"] >= 60 and user["income"] < 100000

def check_ayushman_bharat(user):
    return user["income"] < 150000 and user.get("has_family", True)

def get_eligible_schemes(user):
    schemes = []
    if check_pm_scholarship(user):
        schemes.append("PM Scholarship")
    if check_old_age_pension(user):
        schemes.append("Old Age Pension")
    if check_ayushman_bharat(user):
        schemes.append("Ayushman Bharat")
    return schemes
