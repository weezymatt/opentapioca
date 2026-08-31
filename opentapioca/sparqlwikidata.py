import requests
import pdb
def sparql_wikidata(query_string, endpoint='https://query.wikidata.org/sparql'):
    results = requests.get(
        url=endpoint,
        params={'query': query_string, 'format': 'json'},
        headers={'User-Agent': 'OpenTapioca (https://github.com/opentapioca/opentapioca)'},
    )

    try:
        results = results.json()
    except requests.exceptions.RequestException as e:
        # this will fail if the query returns any HTTP error
        raise ValueError(
            f"Query results have not been fetched.\n"
            f"HTTP Status Code: {results.status_code}\n"
            f"{type(e).__module__}.{type(e).__name__}: {e}"
        )

    return results['results']