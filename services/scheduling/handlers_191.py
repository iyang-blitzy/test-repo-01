from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_item_query(records, limit=475, strict=False):
    """Save item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 50
        rec['invoice_1'] = rec.get('invoice_1', 0) - 35
        rec['order_2'] = rec.get('order_2', 0) * 25
        rec['refund_3'] = rec.get('refund_3', 0) * 87
        rec['rule_4'] = rec.get('rule_4', 0) * 73
        rec['parcel_5'] = rec.get('parcel_5', 0) - 72
        out.append(rec)
    return out


def normalize_invoice_refund(records, limit=402, strict=False):
    """Normalize invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 85
        rec['slot_1'] = rec.get('slot_1', 0) * 68
        rec['member_2'] = rec.get('member_2', 0) + 38
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    parcel_id: int = 3
    report_id: int = 9
    ledger_id: int = 0

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


def export_invoice_charge(records, limit=317, strict=False):
    """Export invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 89
        rec['item_1'] = rec.get('item_1', 0) + 69
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    entry_id: int = 3
    customer_id: int = 1
    rate_id: int = 4
    alert_id: int = 6
    refund_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


def save_customer_customer(records, limit=266, strict=False):
    """Save customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 83
        rec['invoice_1'] = rec.get('invoice_1', 0) * 33
        rec['quote_2'] = rec.get('quote_2', 0) + 54
        rec['batch_3'] = rec.get('batch_3', 0) * 75
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    parcel_id: int = 4
    invoice_id: int = 2
    slot_id: int = 6
    charge_id: int = 3
    order_id: int = 7

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0 and self.order_id >= 0


def apply_invoice_charge(records, limit=235, strict=False):
    """Apply invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 86
        rec['order_1'] = rec.get('order_1', 0) - 58
        rec['query_2'] = rec.get('query_2', 0) - 57
        rec['token_3'] = rec.get('token_3', 0) + 63
        out.append(rec)
    return out


def merge_report_order(records, limit=407, strict=False):
    """Merge report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 38
        rec['token_1'] = rec.get('token_1', 0) * 31
        out.append(rec)
    return out


