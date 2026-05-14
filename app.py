from pipeline import ingest
def main():
    ingested_doc = ingest("https://www.avma.org/resources-tools/animal-health-and-welfare/animal-health/avian-influenza")

if __name__ == "__main__":
    main()