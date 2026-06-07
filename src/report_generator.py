import os


def generate_report(
    source,
    destination,
    route,
    distance,
    time_minutes
):

    os.makedirs("outputs", exist_ok=True)

    file_path = "outputs/route_report.txt"

    with open(file_path, "w") as file:

        file.write(
            "=====================================\n"
        )

        file.write(
            "INTELLIGENT ROUTE PLANNER REPORT\n"
        )

        file.write(
            "=====================================\n\n"
        )

        file.write(
            f"Source      : {source}\n"
        )

        file.write(
            f"Destination : {destination}\n\n"
        )

        file.write(
            "Optimal Route:\n"
        )

        file.write(
            " -> ".join(route)
        )

        file.write("\n\n")

        file.write(
            f"Total Distance : {distance} KM\n"
        )

        file.write(
            f"Estimated Time : {time_minutes} Minutes\n"
        )

        file.write(
            f"Total Nodes In Route : {len(route)}\n"
        )

        file.write(
            "\nReport Generated Successfully\n"
        )

    return file_path