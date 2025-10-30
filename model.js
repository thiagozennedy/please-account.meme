function tempOther(ano) {

    if (ano == new Date().getFullYear()) {
        ano = ano + 5
        console.log("Como não vi isso antes? Meu senhor como eu era burro kkkk")
        tempOther(ano)

    } else {
        tempOther(ano)
    }
}
