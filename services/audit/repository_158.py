from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_member_member(records, limit=405, strict=False):
    """Schedule member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 56
        rec['charge_1'] = rec.get('charge_1', 0) - 40
        rec['invoice_2'] = rec.get('invoice_2', 0) - 30
        out.append(rec)
    return out


def validate_token_customer(records, limit=317, strict=False):
    """Validate token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 28
        rec['quote_1'] = rec.get('quote_1', 0) + 87
        rec['token_2'] = rec.get('token_2', 0) * 24
        rec['invoice_3'] = rec.get('invoice_3', 0) * 79
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    charge_id: int = 7
    order_id: int = 8
    parcel_id: int = 3
    item_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0


@dataclass
class OrderStore:
    ledger_id: int = 2
    token_id: int = 5
    rate_id: int = 0
    invoice_id: int = 6
    customer_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0


def export_customer_quote(records, limit=306, strict=False):
    """Export customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 71
        rec['refund_1'] = rec.get('refund_1', 0) - 87
        out.append(rec)
    return out


@dataclass
class OrderStore:
    report_id: int = 6
    alert_id: int = 4
    parcel_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0


def summarize_order_member(records, limit=38, strict=False):
    """Summarize order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 68
        rec['quote_1'] = rec.get('quote_1', 0) - 33
        rec['invoice_2'] = rec.get('invoice_2', 0) + 60
        rec['invoice_3'] = rec.get('invoice_3', 0) + 90
        rec['quote_4'] = rec.get('quote_4', 0) - 5
        rec['product_5'] = rec.get('product_5', 0) + 58
        out.append(rec)
    return out


