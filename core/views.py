from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product, Order, AffiliateProfile, ReferralClick


# ✅ REGISTER
@api_view(['POST'])
def register(request):
    return Response({"message": "User registered successfully"})


# ✅ VISIT PRODUCT (TRACKING + SESSION)
@api_view(['GET'])
def visit_product(request, product_id):
    ref = request.GET.get('ref')

    affiliate = None
    if ref:
        try:
            affiliate = AffiliateProfile.objects.get(id=ref)

            # 🔥 Track click
            ReferralClick.objects.create(
                affiliate=affiliate,
                product_id=product_id,
                ip_address=request.META.get('REMOTE_ADDR')
            )

            # 🔥 Save in session
            request.session['affiliate_id'] = affiliate.id

        except AffiliateProfile.DoesNotExist:
            pass

    return Response({
        "message": "Product visited",
        "affiliate": affiliate.id if affiliate else None
    })


# ✅ CREATE ORDER (WITH AFFILIATE)
@api_view(['POST'])
def create_order(request):
    
    product_id = request.data.get('product_id')

    if not product_id:
        return Response({"error": "product_id required"}, status=400)

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=404)

    # 🔥 Get affiliate from session
    affiliate_id = request.session.get('affiliate_id')
    affiliate = None

    if affiliate_id:
        try:
            affiliate = AffiliateProfile.objects.get(id=affiliate_id)
        except AffiliateProfile.DoesNotExist:
            pass

    order = Order.objects.create(product=product, affiliate=affiliate)

    return Response({
        "message": "Order created successfully",
        "order_id": order.id,
        "total_amount": order.total_amount
    })


from .models import Order, Commission

@api_view(['GET'])
def dashboard(request):
    orders = Order.objects.all()

    total_orders = orders.count()
    total_revenue = sum([order.total_amount for order in orders])

    commissions = Commission.objects.all()

    total_commission = sum([c.amount for c in commissions])
    pending_commission = sum([c.amount for c in commissions if c.status == 'pending'])
    paid_commission = sum([c.amount for c in commissions if c.status == 'paid'])

    return Response({
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "total_commission": total_commission,
        "pending_commission": pending_commission,
        "paid_commission": paid_commission
    })
from .models import Coupon

@api_view(['POST'])
def generate_coupon(request):
    affiliate_id = request.data.get('affiliate_id')

    try:
        affiliate = AffiliateProfile.objects.get(id=affiliate_id)
    except AffiliateProfile.DoesNotExist:
        return Response({"error": "Affiliate not found"}, status=404)

    coupon = Coupon.objects.create(affiliate=affiliate)

    return Response({
        "coupon_code": coupon.code,
        "discount": coupon.discount_percent
    })