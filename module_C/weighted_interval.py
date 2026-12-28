
from bisect import bisect_right


def weighted_interval_scheduling(jobs):
    """
    Solve weighted interval scheduling using dynamic programming.

    Each job is a dictionary:
        {
            "start": 1,
            "finish": 3,
            "value": 50
        }

    Returns:
        maximum_value, selected_original_indices
    """
    if any(job["finish"] < job["start"] for job in jobs):
        raise ValueError("A job cannot finish before it starts.")

    # Keep original indices for reconstruction.
    indexed_jobs = [
        {
            "start": job["start"],
            "finish": job["finish"],
            "value": job["value"],
            "original_index": i
        }
        for i, job in enumerate(jobs)
    ]

    # Sort jobs by finishing time.
    indexed_jobs.sort(key=lambda job: job["finish"])

    n = len(indexed_jobs)

    if n == 0:
        return 0, []

    finishes = [
        job["finish"] for job in indexed_jobs
    ]

    # p[i] = index of the last compatible job before job i.
    predecessors = []

    for i in range(n):
        previous = bisect_right(
            finishes,
            indexed_jobs[i]["start"],
            0,
            i
        ) - 1

        predecessors.append(previous)

    # dp[i] = maximum value using the first i jobs.
    dp = [0] * (n + 1)

    for i in range(1, n + 1):
        job = indexed_jobs[i - 1]

        include = (
            job["value"]
            + dp[predecessors[i - 1] + 1]
        )

        exclude = dp[i - 1]

        dp[i] = max(include, exclude)

    # Reconstruct selected jobs.
    selected_indices = []
    i = n

    while i > 0:
        job = indexed_jobs[i - 1]

        include = (
            job["value"]
            + dp[predecessors[i - 1] + 1]
        )

        if include > dp[i - 1]:
            selected_indices.append(job["original_index"])
            i = predecessors[i - 1] + 1
        else:
            i -= 1

    selected_indices.reverse()

    return dp[n], selected_indices
