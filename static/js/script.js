function startAnalysis(){


    const loader = document.getElementById("loading");


    if(loader){

        loader.style.display="block";

    }


}



window.onload=function(){


    const cards=document.querySelectorAll(".card");


    cards.forEach((card,index)=>{


        card.style.animation=

        `fadeDown ${0.3+index/10}s`;

    });


};