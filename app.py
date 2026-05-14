from pipeline import ingest
def main():
    ingested_doc = ingest("https://www.avma.org/resources-tools/animal-health-and-welfare/animal-health/avian-influenza")
    print(ingested_doc.markdown_content)

if __name__ == "__main__":
    main()