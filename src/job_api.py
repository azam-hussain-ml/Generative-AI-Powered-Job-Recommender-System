import os
from urllib.parse import quote
from apify_client import ApifyClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize the Apify Client
apify_client = ApifyClient(os.getenv("APIFY_API_TOKEN"))


def fetch_linkedin_jobs(search_query, location="Pakistan", rows=10):
    """Fetch LinkedIn jobs by constructing a clean, high-probability search URL."""
    
    # SAFETY CHECK: Agar 'search_query' aik list ya comma-separated string hai, 
    # to pehla specific main title extract kar lein (e.g., 'Machine Learning Engineer')
    if isinstance(search_query, list):
        query_string = search_query[0]
    elif "," in str(search_query):
        query_string = [q.strip() for q in search_query.split(",") if q.strip()][0]
    else:
        query_string = str(search_query)

    # Clean URL character encoding
    encoded_query = quote(query_string)
    encoded_location = quote(location)
    
    # High-success baseline LinkedIn search URL structural format
    linkedin_url = f"https://www.linkedin.com/jobs/search/?keywords={encoded_query}&location={encoded_location}"

    # Build input payload matching actor specs
    run_input = {
        "urls": [linkedin_url],
        "scrapeCompany": True,
        "maxJobs": rows,  
        "proxy": {
            "useApifyProxy": True,
            "apifyProxyGroups": ["RESIDENTIAL"],
        },
    }

    # Execute the request directly through the active client object
    run = apify_client.actor("hKByXkMQaC5Qt9UMN").call(run_input=run_input)

    # Return standard dataset payload array
    jobs = list(apify_client.dataset(run.default_dataset_id).iterate_items())

    return jobs