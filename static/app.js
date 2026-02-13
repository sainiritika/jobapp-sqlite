const BASE_URL="http://127.0.0.1:8000";

window.login=function(){
    const pass=document.getElementById("password").value;
    const email=document.getElementById("email").value;
    const formdata=new URLSearchParams();
    formdata.append("username",email);
    formdata.append("password",pass);
    fetch(`${BASE_URL}/login`,{
    method:"POST",
    headers:{
        "Content-Type":"application/x-www-form-urlencoded"
    },
    body:formdata
    })
    .then(res=>{
        console.log("status",res.status);
        return res.json();
    })
    .then(data=>{
        if(data.access_token){
            localStorage.setItem("token",data.access_token);
            localStorage.setItem("user_name",data.user_name);
            localStorage.setItem("role",data.role);
            localStorage.setItem("user_id",data.user_id);
            if(data.role==="Recruiter"){
                window.location.href="/recruiter.html";
            }
            else{
                window.location.href="/candidate.html";
            }
        }
        else{
            alert(data.detail || "login failed");
        }
    });
};