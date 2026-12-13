"""Record exact bytes of the two sources opened for the incidence comparison."""
import ch04_fetch_primary_s6_s7 as fetcher

fetcher.SOURCES = {
    "conrad_trace2006": "https://math.stanford.edu/~conrad/papers/Kktrace.pdf",
    "achter_casalaina_martin_vial2023": "https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf",
}

if __name__ == "__main__":
    fetcher.main()
