"""S1 ve sonraki senaryolar için Django görünüm (web) testleri."""


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_search_form_elements(client):
    response = client.get("/")
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "<form" in html
    assert 'id="student-no"' in html
    assert 'name="student_no"' in html
    assert 'type="text"' in html
    assert 'id="search-button"' in html


def test_s1_initial_message_and_no_result_card(client):
    response = client.get("/")
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'id="search-message"' in html
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html


def test_s2_valid_search_shows_student_card(client):
    response = client.get("/", {"student_no": "20260001"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulundu." in html
    assert 'id="student-result"' in html
    assert 'id="result-student-no"' in html
    assert 'id="result-full-name"' in html
    assert "20260001" in html
    assert "Ada Deniz" in html


def test_s3_valid_search_shows_second_student(client):
    response = client.get("/", {"student_no": "20260002"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulundu." in html
    assert "20260002" in html
    assert "Ege Kaya" in html


def test_s4_unknown_search_shows_not_found_without_result_card(client):
    response = client.get("/", {"student_no": "99999999"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulunamadı." in html
    assert 'id="student-result"' not in html


def test_s6_empty_search_shows_prompt_without_result_card(client):
    response = client.get("/", {"student_no": ""})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html

def test_e1_search_with_surrounding_whitespace_and_only_spaces(client):
    res_valid = client.get("/", {"student_no": "  20260001  "})
    html_valid = res_valid.content.decode("utf-8")
    assert res_valid.status_code == 200
    assert "Öğrenci bulundu." in html_valid
    assert "Ada Deniz" in html_valid

    res_spaces = client.get("/", {"student_no": "   "})
    html_spaces = res_spaces.content.decode("utf-8")
    assert res_spaces.status_code == 200
    assert "Öğrenci numarası giriniz." in html_spaces
    assert 'id="student-result"' not in html_spaces