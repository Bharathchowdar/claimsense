const API_BASE = "";

window.onload = () => {
    loadDashboard();
    loadClaims();
};

async function loadDashboard() {

    try {

        const response = await fetch(
            "/api/dashboard"
        );

        const data = await response.json();

        document.getElementById(
            "totalClaims"
        ).innerText =
            data.total_claims;

        document.getElementById(
            "awaitingReview"
        ).innerText =
            data.awaiting_review;

        document.getElementById(
            "highRiskClaims"
        ).innerText =
            data.high_risk_claims;

        document.getElementById(
            "missingDocs"
        ).innerText =
            data.claims_missing_documents;

    } catch (error) {

        console.error(error);
    }
}

async function loadClaims() {

    try {

        const response =
            await fetch(
                "/api/claims"
            );

        const claims =
            await response.json();

        const tbody =
            document.querySelector(
                "#claimsTable tbody"
            );

        tbody.innerHTML = "";

        claims.forEach(claim => {

            const row =
                document.createElement(
                    "tr"
                );

            row.innerHTML = `
                <td>${claim.claim_id}</td>
                <td>${claim.customer_name}</td>
                <td>${claim.policy_type}</td>
                <td>₹${claim.claim_amount}</td>
                <td>${claim.investigation_status}</td>
            `;

            row.onclick = () => {

                document.getElementById(
                    "claimId"
                ).value =
                    claim.claim_id;

                document.getElementById(
                    "decisionClaim"
                ).value =
                    claim.claim_id;
            };

            tbody.appendChild(row);
        });

    } catch (error) {

        console.error(error);

        alert(
            "Failed to load claims."
        );
    }
}

async function analyseClaim() {

    const claimId =
        document.getElementById(
            "claimId"
        ).value.trim();

    if (!claimId) {

        alert(
            "Enter a claim ID."
        );

        return;
    }

    const resultArea =
        document.getElementById(
            "investigationResult"
        );

    resultArea.textContent =
        "Loading analysis...";

    try {

        const response =
            await fetch(
                `/api/claims/${claimId}/analyse`,
                {
                    method: "POST"
                }
            );

        const result =
            await response.json();

        resultArea.textContent =
            JSON.stringify(
                result,
                null,
                2
            );

    } catch (error) {

        resultArea.textContent =
            "Analysis failed.";
    }
}

async function investigateClaim() {

    const claimId =
        document.getElementById(
            "claimId"
        ).value.trim();

    if (!claimId) {

        alert(
            "Enter a claim ID."
        );

        return;
    }

    const resultArea =
        document.getElementById(
            "investigationResult"
        );

    resultArea.textContent =
        "Running investigation...";

    try {

        const response =
            await fetch(
                `/api/claims/${claimId}/investigate`,
                {
                    method: "POST"
                }
            );

        const result =
            await response.json();

        resultArea.textContent =
            JSON.stringify(
                result,
                null,
                2
            );

    } catch (error) {

        resultArea.textContent =
            "Investigation failed.";
    }
}

async function sendChat() {

    const input =
        document.getElementById(
            "chatInput"
        );

    const message =
        input.value.trim();

    if (!message) {

        return;
    }

    const box =
        document.getElementById(
            "chatBox"
        );

    box.innerHTML += `
        <div class="chat-message user">
            ${message}
        </div>
    `;

    input.value = "";

    try {

        const response =
            await fetch(
                "/api/chat",
                {
                    method: "POST",
                    headers: {
                        "Content-Type":
                        "application/json"
                    },
                    body: JSON.stringify({
                        message
                    })
                }
            );

        const data =
            await response.json();

        box.innerHTML += `
            <div class="chat-message bot">
                <pre>
${JSON.stringify(
    data,
    null,
    2
)}
                </pre>
            </div>
        `;

        box.scrollTop =
            box.scrollHeight;

    } catch (error) {

        box.innerHTML += `
        <div class="chat-message bot">
            Error contacting server.
        </div>
        `;
    }
}

async function submitDecision(
    status
) {

    const claimId =
        document.getElementById(
            "decisionClaim"
        ).value.trim();

    if (!claimId) {

        alert(
            "Enter claim ID."
        );

        return;
    }

    const confirmed =
        confirm(
            `Are you sure you want to update ${claimId} to ${status}?`
        );

    try {

        const response =
            await fetch(
                `/api/claims/${claimId}/decision`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                        "application/json"
                    },

                    body: JSON.stringify({
                        status: status,
                        confirmed: confirmed
                    })
                }
            );

        const result =
            await response.json();

        document.getElementById(
            "decisionResult"
        ).innerHTML =
            `
            <pre>
${JSON.stringify(
    result,
    null,
    2
)}
            </pre>
            `;

        loadClaims();

    } catch (error) {

        document.getElementById(
            "decisionResult"
        ).innerHTML =
            `
            <div class='error'>
                Failed to update.
            </div>
            `;
    }
}