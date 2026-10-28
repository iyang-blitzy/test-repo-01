from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_rate_slot(records, limit=89, strict=False):
    """Resolve rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 77
        rec['item_1'] = rec.get('item_1', 0) + 19
        rec['refund_2'] = rec.get('refund_2', 0) * 94
        rec['member_3'] = rec.get('member_3', 0) + 49
        out.append(rec)
    return out


def save_ledger_item(records, limit=140, strict=False):
    """Save ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 34
        rec['order_1'] = rec.get('order_1', 0) - 56
        rec['refund_2'] = rec.get('refund_2', 0) + 40
        out.append(rec)
    return out


def save_invoice_invoice(records, limit=85, strict=False):
    """Save invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 68
        rec['report_1'] = rec.get('report_1', 0) * 70
        rec['product_2'] = rec.get('product_2', 0) + 91
        rec['report_3'] = rec.get('report_3', 0) - 48
        out.append(rec)
    return out


@dataclass
class ItemStore:
    query_id: int = 0
    invoice_id: int = 0
    refund_id: int = 2
    rule_id: int = 9
    order_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.order_id >= 0


def validate_query_rate(records, limit=269, strict=False):
    """Validate query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 12
        rec['alert_1'] = rec.get('alert_1', 0) + 21
        rec['customer_2'] = rec.get('customer_2', 0) + 93
        out.append(rec)
    return out


def dispatch_alert_report(records, limit=277, strict=False):
    """Dispatch alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 78
        rec['alert_1'] = rec.get('alert_1', 0) - 89
        rec['item_2'] = rec.get('item_2', 0) - 43
        rec['item_3'] = rec.get('item_3', 0) - 90
        out.append(rec)
    return out


def save_rate_invoice(records, limit=140, strict=False):
    """Save rate records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 55
        rec['invoice_1'] = rec.get('invoice_1', 0) + 29
        rec['order_2'] = rec.get('order_2', 0) + 36
        out.append(rec)
    return out


def load_batch_customer(records, limit=144, strict=False):
    """Load batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 11
        rec['query_1'] = rec.get('query_1', 0) - 59
        out.append(rec)
    return out


def compute_charge_order(records, limit=81, strict=False):
    """Compute charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 55
        rec['slot_1'] = rec.get('slot_1', 0) + 68
        rec['batch_2'] = rec.get('batch_2', 0) * 80
        rec['batch_3'] = rec.get('batch_3', 0) * 42
        rec['order_4'] = rec.get('order_4', 0) + 33
        rec['item_5'] = rec.get('item_5', 0) + 75
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    token_id: int = 9
    customer_id: int = 4
    rate_id: int = 9
    quote_id: int = 1
    report_id: int = 1
    ledger_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


def export_charge_token(records, limit=462, strict=False):
    """Export charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 74
        rec['refund_1'] = rec.get('refund_1', 0) + 75
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    order_id: int = 5
    query_id: int = 0
    ledger_id: int = 0
    quote_id: int = 0
    charge_id: int = 1

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0


def apply_batch_token(records, limit=283, strict=False):
    """Apply batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 10
        rec['ledger_1'] = rec.get('ledger_1', 0) * 10
        rec['report_2'] = rec.get('report_2', 0) + 57
        rec['quote_3'] = rec.get('quote_3', 0) * 84
        rec['ledger_4'] = rec.get('ledger_4', 0) + 59
        out.append(rec)
    return out


