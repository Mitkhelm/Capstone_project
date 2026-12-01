import pytest


@pytest.mark.parametrize("query", ["чизбургер"])
def test_search_success(search_api, query):
    res = search_api.search(query)
    assert res.status_code == 200

    data = res.json()
    assert search_api.get_found_count(data) > 0
    assert search_api.has_filters_block(data)


@pytest.mark.parametrize("query", [""])
def test_search_empty_query(search_api, query):
    res = search_api.search(query)
    assert res.status_code in (200, 400)
    if res.status_code == 200:
        assert search_api.get_found_count(res.json()) == 0


@pytest.mark.parametrize("query", ["несуществующий_товар_99999"])
def test_search_not_found(search_api, query):
    res = search_api.search(query)
    assert res.status_code == 200
    assert search_api.get_found_count(res.json()) == 0
