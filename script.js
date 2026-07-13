async function generateDocs(){

    let code = document.getElementById("codeInput").value;


    if(code===""){
        alert("Please enter code");
        return;
    }


    let response = await fetch(
        "http://127.0.0.1:5000/generate",
        {
            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                code:code
            })
        }
    );


    let data = await response.json();


    document.getElementById("output").innerText =
    data.documentation;

}