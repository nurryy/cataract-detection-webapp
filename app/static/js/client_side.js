$(document).ready(function(){
  
  // -[Animasi Scroll]---------------------------
  
  $(".navbar a, footer a[href='#page']").on('click', function(event) {
    if (this.hash !== "") {
      event.preventDefault();
      var hash = this.hash;
      $('html, body').animate({
        scrollTop: $(hash).offset().top
      }, 900, function(){
        window.location.hash = hash;
      });
    } 
  });
  
  $(window).scroll(function() {
    $(".slideanim").each(function(){
      var pos = $(this).offset().top;
      var winTop = $(window).scrollTop();
        if (pos < winTop + 600) {
          $(this).addClass("slide");
        }
    });
  });
  
  // -[Prediksi Model]---------------------------
  
  // Fungsi untuk memanggil API ketika tombol prediksi ditekan
  $("#prediksi_submit").click(function(e) {
    e.preventDefault();
	
	// Get File Gambar yg telah diupload pengguna
    var file_data = $('#input_gambar').prop('files')[0];   
    var pics_data = new FormData();                  
    pics_data.append('file', file_data);

	// Panggil API dengan timeout 1 detik (1000 ms)
    setTimeout(function() {
	  try {
			$.ajax({
				url         : "/api/deteksi",
				type        : "POST",
				data        : pics_data,
				processData : false,
				contentType : false,
				success     : function(res){
					// Ambil hasil prediksi dan path gambar yang diprediksi dari API
					res_data_prediksi   = res['prediksi']
					res_gambar_prediksi = res['gambar_prediksi']
					
					// Tampilkan hasil prediksi ke halaman web
					generate_prediksi(res_data_prediksi, res_gambar_prediksi); 
			  }
			});
		}
		catch(e) {
			// Jika gagal memanggil API, tampilkan error di console
			console.log("Gagal !");
			console.log(e);
		} 
    }, 1000)  
  })
   

  
.then(data => {
  if (data.status === "ok") {
    document.getElementById("hasilPrediksi").innerText = "Hasil: " + data.prediksi;
    document.getElementById("confidenceText").innerText = "Keyakinan: " + data.confidence + "%";
  } else {
    document.getElementById("hasilPrediksi").innerText = "Terjadi kesalahan: " + data.message;
  }
})
