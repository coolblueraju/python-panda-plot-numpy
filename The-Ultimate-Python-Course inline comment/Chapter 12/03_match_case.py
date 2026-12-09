# Chapter 12 example: use match/case pattern matching for HTTP status codes.
def http_status(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Unknown status"

print(http_status(5007))  # example of an unmatched value