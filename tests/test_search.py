from jobfeed.feed import search


def test_search_normalizes_city_and_matches_title_case_insensitively():
    jobs = [
        {
            "company": "Acme",
            "title": "Data Analyst",
            "city": "PUNE",
            "experience": "1-3 years",
        },
        {
            "company": "Acme",
            "title": "Senior Analyst",
            "city": "Pune",
            "experience": "2+ years",
        },
    ]

    assert [job["title"] for job in search(jobs, city="pune", role_contains="ANALYST")] == [
        "Data Analyst"
    ]


def test_search_can_include_non_fresher_roles():
    jobs = [
        {
            "company": "Acme",
            "title": "Senior Analyst",
            "city": "Pune",
            "experience": "2+ years",
        }
    ]

    assert search(jobs, role_contains="analyst") == []
    assert search(jobs, role_contains="analyst", fresher_only=False) == jobs
