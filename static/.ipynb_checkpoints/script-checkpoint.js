document
    .getElementById("search-btn")
    .addEventListener(
        "click",
        searchMolecule
    );

async function searchMolecule() {

    const query =
        document.getElementById(
            "query"
        ).value;

    const top_n =
        parseInt(

            document.getElementById(
                "top_n"
            ).value
        );

    const resultsDiv =
        document.getElementById(
            "results"
        );

    resultsDiv.innerHTML =
        "<p>Searching...</p>";

    try {

        const response = await fetch(

            "/search",

            {

                method: "POST",

                headers: {

                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({

                    query: query,

                    top_n: top_n
                })
            }
        );

        const data =
            await response.json();

        resultsDiv.innerHTML = "";

        if (
            data.status === "error"
        ) {

            resultsDiv.innerHTML = `

                <p>
                    ${data.message}
                </p>
            `;

            return;
        }

        data.results.forEach(

            (item, index) => {

                resultsDiv.innerHTML += `

                    <div class="card">

                        <h3>

                            Rank ${index + 1}

                        </h3>

                        <p>

                            ID:
                            ${item.id}

                        </p>

                        <p>

                            Similarity:
                            ${item.similarity.toFixed(4)}

                        </p>

                        <p>

                            SMILES:
                            ${item.smiles}

                        </p>

                    </div>
                `;
            }
        );

    } catch (error) {

        resultsDiv.innerHTML = `

            <p>
                Error occurred
            </p>
        `;

        console.log(error);
    }
}