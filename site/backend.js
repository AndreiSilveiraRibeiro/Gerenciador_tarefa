const botaoentrar = document.querySelector("#botaoentrar")
const botaoregistrar = document.querySelector("#botaoregistrar")
const botaoesqueci = document.querySelector("#botaoesqueci")

function login() {

    const nomecompleto = document.querySelector("#nomecompleto").value;
    const inputnome = document.querySelector("#nomecompleto")
    const senha = document.querySelector("#senha").value
    const inputsenha = document.querySelector("#senha")
    
    if (nomecompleto <= 2) {

        alert("Digite algo no campo do nome!")

        inputnome.focus()

        return;

    }

    if (!/^[a-zA-ZÀ-ÿ]{3,}(?:\s+[a-zA-ZÀ-ÿ]{2,})+$/.test(nomecompleto)) {
        
        alert("Nome errado!")

        inputnome.focus()

        return;
        
    }

    if (senha.length <= 5) {

        alert("Digite algo no campo da senha!")

        inputsenha.focus()

        return;

    }

    alert(`${nomecompleto}, ${senha}`);


}

function registrar() {

    const nomecompleto = document.querySelector("#nomecompleto").value
    const inputnome = document.querySelector("#nomecompleto")
    const senha = document.querySelector("#senha").value
    const inputsenha = document.querySelector("#senha")
    const repetir = document.querySelector("#repetirsenha").value
    const inputrepetir = document.querySelector("#repetirsenha")

    if (nomecompleto.length <= 2) {

        alert("Digite algo no campo do nome!")

        inputnome.focus()

        return;

    }

    if (!/^[a-zA-ZÀ-ÿ]{3,}(?:\s+[a-zA-ZÀ-ÿ]{2,})+$/.test(nomecompleto)) {
        
        alert("Nome errado!")

        inputnome.focus()

        return;
        
    }

    if (senha.length <= 5) {

        alert("Digite algo no campo senha!")

        inputsenha.focus()

        return;

    }

    if (repetir.length <= 5) {

        alert("Digite algo no campo repetir senha!")

        inputrepetir.focus()

        return;

    }

    if (senha != repetir) {

        alert("Senhas não são parecidas")

        inputsenha.focus()

        return;

    }

    alert(`${nomecompleto}, ${senha}, ${repetir}`)

}

function recuperar () {

    const nomecompleto = document.querySelector("#nomecompleto").value
    const inputnome = document.querySelector("#nomecompleto")
    const senha = document.querySelector("#senha").value
    const inputsenha = document.querySelector("#senha")
    const repetir = document.querySelector("#repetirsenha").value
    const inputrepetir = document.querySelector("#repetirsenha")

    if (nomecompleto.length <= 3) {

        alert("Digite algo no campo do nome e mais de 2 caracteres!")
        
        inputnome.focus()
        
        return;

    }

    if (!/^[a-zA-ZÀ-ÿ]{3,}(?:\s+[a-zA-ZÀ-ÿ]{2,})+$/.test(nomecompleto)) {
        
        alert("Nome errado!")

        inputnome.focus()

        return;
        
    }

    if (senha.length <= 5) {

        alert("Digite algo no campo senha!")

        inputsenha.focus()

        return;

    }

    if (repetir.length <= 5) {

        alert("Digite algo no campo repetir senha!")

        inputrepetir.focus()

        return;

    }

    if (senha != repetir) {

        alert("Senhas não são parecidas")

        inputsenha.focus()

        return;

    }

    alert(`${nomecompleto}, ${senha}, ${repetir}`)

}

if (botaoentrar) {

    botaoentrar.addEventListener("click", login)

}

if (botaoregistrar) {

    botaoregistrar.addEventListener("click", registrar)

}

if (botaoesqueci) {

    botaoesqueci.addEventListener("click", recuperar)

}