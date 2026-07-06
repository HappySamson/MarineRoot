(function ($) {
    "use strict";

    // Spinner
    var spinner = function () {
        setTimeout(function () {
            if ($('#spinner').length > 0) {
                $('#spinner').removeClass('show');
            }
        }, 1);
    };
    spinner(0);
    
    
    // Initiate the wowjs
    new WOW().init();


    // Fixed Navbar
    $(window).scroll(function () {
        if ($(window).width() < 992) {
            if ($(this).scrollTop() > 45) {
                $('.fixed-top').addClass('bg-white shadow');
            } else {
                $('.fixed-top').removeClass('bg-white shadow');
            }
        } else {
            if ($(this).scrollTop() > 45) {
                $('.fixed-top').addClass('bg-white shadow').css('top', -45);
            } else {
                $('.fixed-top').removeClass('bg-white shadow').css('top', 0);
            }
        }
    });
    
    
   // Back to top button
   $(window).scroll(function () {
    if ($(this).scrollTop() > 300) {
        $('.back-to-top').fadeIn('slow');
    } else {
        $('.back-to-top').fadeOut('slow');
    }
    });
    $('.back-to-top').click(function () {
        $('html, body').animate({scrollTop: 0}, 1500, 'easeInOutExpo');
        return false;
    });

    // Enhanced module card interactions
    $('.module-card').on('mouseenter', function () {
        $(this).addClass('active');
    }).on('mouseleave', function () {
        $(this).removeClass('active');
    });

    // Smooth scroll for module card links
    $('.module-card').on('click', function (e) {
        // Ripple effect
        var ripple = $('<div class="ripple"></div>');
        $(this).append(ripple);
        
        setTimeout(function () {
            ripple.remove();
        }, 600);
    });

    // Add animation to feature boxes on scroll
    $(window).scroll(function () {
        $('.feature-box').each(function () {
            if ($(this).offset().top <= $(window).scrollTop() + $(window).height() - 100) {
                $(this).addClass('animated fadeInUp');
            }
        });
    });

    // Module card stagger animation
    var moduleCards = $('.module-card');
    moduleCards.each(function (index) {
        $(this).css({
            'animation-delay': (index * 0.1) + 's'
        });
    });

    // Testimonial carousel
    $(".testimonial-carousel").owlCarousel({
        autoplay: true,
        smartSpeed: 1500,
        dots: false,
        loop: true,
        margin: 25,
        nav : true,
        navText : [
            '<i class="bi bi-arrow-left"></i>',
            '<i class="bi bi-arrow-right"></i>'
        ],
        responsive: {
            0:{
                items:1
            },
            768:{
                items:1
            },
            992:{
                items:2
            },
            1200:{
                items:3
            }
        }
    });

})(jQuery);

