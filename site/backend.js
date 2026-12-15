const botaoentrar = document.querySelector("#botaoentrar")
const botaoregistrar = document.querySelector("#botaoregistrar")
const botaoesqueci = document.querySelector("#botaoesqueci")
const botaorecuperar = document.querySelector("#botaorecuperar")

async function login() {

    const nomecompleto = document.querySelector("#nomecompleto").value;
    const inputnome = document.querySelector("#nomecompleto")
    const senha = document.querySelector("#senha").value
    const inputsenha = document.querySelector("#senha")

    if (!/^[a-zA-ZÀ-ÿ]{3,}(?:\s+[a-zA-ZÀ-ÿ]{2,})+$/.test(nomecompleto)) {
        
        alert("Nome no formato errado!")

        inputnome.focus()

        return;
        
    }

    if (senha.length <= 5) {

        alert("Digite algo no campo da senha!")

        inputsenha.focus()

        return;

    }

    const resposta = await fetch("http://127.0.0.1:5000/login", {

        method: 'POST',

        headers: {

            'Content-Type': 'application/json'

        },

        body: JSON.stringify({

            nome: nomecompleto,
            senha: senha

        })

    })

    const dados = await resposta.json()

    if (!resposta.ok) {

        alert(dados.erro)
        return

    }

    alert(dados.msg)
    inputnome.value = ''
    inputsenha.value = ''
        

}

async function registrar() {

    const nomecompleto = document.querySelector("#nomecompleto").value
    const inputnome = document.querySelector("#nomecompleto")
    const senha = document.querySelector("#senha").value
    const inputsenha = document.querySelector("#senha")
    const repetir = document.querySelector("#repetirsenha").value
    const inputrepetir = document.querySelector("#repetirsenha")
    const email = document.querySelector("#email").value
    const inputemail = document.querySelector("#email")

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

    if (!/@/) {

        alert("Formato de email errado!")

    }

    const resposta = await fetch("http://127.0.0.1:5000/registrar", {

        method: 'POST',

        headers: {

            'Content-Type': "application/json"

        },

        body: JSON.stringify({

            nome: nomecompleto,
            senha: senha,
            email: email

        })

    })

    const dados = await resposta.json();

    if (!resposta.ok) {

        alert(dados.erro)
        return

    }

    alert(dados.mensagem)

    inputnome.value = ''
    inputsenha.value = ''
    inputrepetir.value = ''
    inputemail.value = ''

}

async function recuperar () {

    const email = document.querySelector("#email").value
    const inputemail = document.querySelector("#email")
    
    if (!/^[a-zA-Z0-9._%+-]+@[a-z]{2,}\.com/.test(email)) {

        alert('Email no formato errado!')

        return;

    }

    const resposta = await fetch("http://127.0.0.1:5000/recuperar", {

        method: 'POST',

        headers: {

            "Content-Type": "application/json"

        },

        body: JSON.stringify({

            email: email

        })

    })

    const dados = await resposta.json()

    if (!resposta.ok) {

        alert(dados.erro)
        return

    }

    alert(dados.msg)

    email = ''

}

async function esqueci () {

    const nomecompleto = document.querySelector("#nomecompleto").value
    const inputnome = document.querySelector("#nomecompleto")
    const senha = document.querySelector("#senha").value
    const inputsenha = document.querySelector("#senha")
    const repetir = document.querySelector("#repetirsenha").value
    const inputrepetir = document.querySelector("#repetirsenha")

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

    botaoentrar.addEventListener("click", () => login())

}

if (botaoregistrar) {

    botaoregistrar.addEventListener("click", () => registrar())

}

if (botaoesqueci) {

    botaoesqueci.addEventListener("click", () => esqueci())

}

if (botaorecuperar) {

    botaorecuperar.addEventListener("click", () => recuperar())

}