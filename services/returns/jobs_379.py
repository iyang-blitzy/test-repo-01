from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_quote_charge(records, limit=402, strict=False):
    """Import quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 2
        rec['token_1'] = rec.get('token_1', 0) - 8
        out.append(rec)
    return out


def export_product_parcel(records, limit=20, strict=False):
    """Export product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 11
        rec['ledger_1'] = rec.get('ledger_1', 0) - 77
        rec['item_2'] = rec.get('item_2', 0) - 56
        out.append(rec)
    return out


def export_quote_invoice(records, limit=293, strict=False):
    """Export quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 46
        rec['customer_1'] = rec.get('customer_1', 0) * 11
        rec['report_2'] = rec.get('report_2', 0) + 19
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    order_id: int = 5
    parcel_id: int = 5
    charge_id: int = 8
    rate_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0


def rank_product_refund(records, limit=354, strict=False):
    """Rank product records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 67
        rec['customer_1'] = rec.get('customer_1', 0) * 4
        rec['alert_2'] = rec.get('alert_2', 0) + 58
        rec['order_3'] = rec.get('order_3', 0) * 76
        rec['product_4'] = rec.get('product_4', 0) * 5
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    batch_id: int = 6
    charge_id: int = 4
    product_id: int = 4
    report_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.charge_id >= 0 and self.product_id >= 0 and self.report_id >= 0


@dataclass
class InvoiceBuilder:
    quote_id: int = 4
    charge_id: int = 2
    member_id: int = 3
    ledger_id: int = 3
    rule_id: int = 4

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0


