// Page Loading Animation

document.addEventListener("DOMContentLoaded",()=>{

    document.body.style.opacity="0";

    setTimeout(()=>{

        document.body.style.transition="0.5s";
        document.body.style.opacity="1";

    },100);


});




// Delete Confirmation

let deleteButtons = document.querySelectorAll(".delete");


deleteButtons.forEach(btn=>{

    btn.addEventListener("click",(e)=>{


        let confirmDelete = confirm(
        "Are you sure you want to delete this product?"
        );


        if(!confirmDelete){

            e.preventDefault();

        }


    });


});




// Button Animation

let buttons=document.querySelectorAll("button");


buttons.forEach(button=>{


button.addEventListener("mouseover",()=>{

    button.style.transform="scale(1.05)";

});


button.addEventListener("mouseout",()=>{

    button.style.transform="scale(1)";

});


});





// Product Search Function

function searchProduct(){


    let input=document
    .getElementById("search")
    .value
    .toLowerCase();


    let rows=document
    .querySelectorAll("table tr");


    rows.forEach((row,index)=>{


        if(index==0)
            return;


        let text=row.innerText.toLowerCase();



        if(text.includes(input)){


            row.style.display="";


        }

        else{


            row.style.display="none";


        }


    });


}
// Auto Calculate Total Price

function calculatePrice(){

    let quantity = document.getElementById("quantity").value;

    let unitprice = document.getElementById("unitprice").value;


    let total = quantity * unitprice;


    document.getElementById("totalprice").value = total;

}