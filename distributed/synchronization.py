from distributed.replication import replicate_customers


def synchronize_databases():

    print("\nStarting Database Synchronization...\n")

    try:
        replicate_customers()

        print("\nDatabase Synchronization Completed!")
        print("All branch customer records checked.")
        
    except Exception as error:
        print("Synchronization failed:", error)


if __name__ == "__main__":
    synchronize_databases()