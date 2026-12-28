import dns.resolver

domain = "google.com"
records = ["A","AAAA"]


for record in records:
    print(f"{record} record:")

    try:
        answers = dns.resolver.resolve(domain,record)

        for answer in answers:
            print(answer)

    except dns.resolver.NoAnswer:
        print("no records founded")

    except:
        print("no record founded")




