from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse (""""<style>
                body { font-family: sans-serif; margin: 0; background: #f5f5f5; color: #222; }
                nav { background: #fff; border-bottom: 1px solid #e0e0e0; padding: 12px 24px; display: flex; gap: 16px; }
                nav strong { font-size: 15px; }
                nav a { text-decoration: none; color: #555; font-size: 13px; }
                .page { padding: 24px; }
                h1 { font-size: 20px; margin-bottom: 5px; text-align: center; }
                .subtitle { font-size: 13px; color: #666; margin-bottom: 20px; }
                .cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 20px; }
                .card { background: rgba(111, 66, 193, 0.15); border-radius: 8px; padding: 16px;}
                .label { font-size: 12px; color: #666; }
                .value { font-size: 22px; }
                .section { background: #fff; border-radius: 10px; padding: 16px; margin-bottom: 15px; }
                table { width: 100%; border-collapse: collapse; font-size: 13px; }
                th { text-align: left; padding: 6px; border-bottom: 1px solid #ccc; }
                td { padding: 6px; border-bottom: 1px solid #eee; }
            </style>
                
            <body>

            <div class="page">
                <h1>PANEL COMERCIAL</h1>
                <p class="subtitle">Resumen del sistema</p>

                <div class="cards">
                <div class="card">
                    <p class="label">Cotizaciones</p>
                    <p class="value">0</p>
                </div>
                <div class="card">
                    <p class="label">Reservas activas</p>
                    <p class="value">0</p>
                </div>
                <div class="card">
                    <p class="label">Ventas</p>
                    <p class="value">0</p>
                </div>
                </div>

                <div class="section">
                <h2>Cotizaciones recientes</h2>
                <table>
                    <tr>
                    <th>ID</th><th>Vehiculo</th><th>Cliente</th><th>N Cotizacion</th><th>Fecha creacion</th><th>Fecha vencimiento</th><th>Precio base</th><th>Total</th><th>Estado</th>
                    </tr>
                    <tr><td colspan="5">Sin datos</td></tr>
                </table>
                </div>
                         
            
                <div class="section">
                <h2>Reservas recientes</h2>
                <table>
                     <tr>
                     <th>Vehiculo</th><th>Cliente</th><th>Fecha reserva</th><th>Monto apartado</th><th>Activa</th><th>Notas</th>
                     </tr>
                     <tr><td colspan="6">Sin datos</td></tr>
                </table>
               </div>           


                <div class="section">
                <h2>Ventas recientes</h2>
                <table>
                    <tr>
                    <th>ID</th><th>Vehiculo</th><th>Cliente</th><th>Vendedor</th><th>Fecha</th><th>Precio</th><th>Total</th><th>Estado</th><th>N Factura</th><th>Tipo de pago</th>
                    </tr>
                    <tr><td colspan="5">Sin datos</td></tr>
                </table>
                </div>

            </div>

            </body>""")