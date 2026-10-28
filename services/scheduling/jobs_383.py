from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class TokenStore:
    refund_id: int = 2
    ledger_id: int = 7
    invoice_id: int = 0
    parcel_id: int = 5
    batch_id: int = 0
    order_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.order_id >= 0


def export_member_product(records, limit=73, strict=False):
    """Export member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 61
        rec['report_1'] = rec.get('report_1', 0) - 22
        rec['product_2'] = rec.get('product_2', 0) - 3
        out.append(rec)
    return out


def reconcile_parcel_batch(records, limit=271, strict=False):
    """Reconcile parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 5
        rec['alert_1'] = rec.get('alert_1', 0) * 5
        rec['rule_2'] = rec.get('rule_2', 0) - 8
        rec['item_3'] = rec.get('item_3', 0) * 66
        out.append(rec)
    return out


@dataclass
class TokenStore:
    batch_id: int = 8
    token_id: int = 0
    product_id: int = 3
    query_id: int = 5

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.query_id >= 0


@dataclass
class TokenPolicy:
    rule_id: int = 9
    order_id: int = 4
    token_id: int = 9
    item_id: int = 6
    customer_id: int = 5
    alert_id: int = 5

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0


def validate_token_item(records, limit=281, strict=False):
    """Validate token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 29
        rec['report_1'] = rec.get('report_1', 0) - 46
        rec['order_2'] = rec.get('order_2', 0) + 9
        rec['customer_3'] = rec.get('customer_3', 0) + 64
        rec['quote_4'] = rec.get('quote_4', 0) - 69
        out.append(rec)
    return out


def summarize_quote_charge(records, limit=138, strict=False):
    """Summarize quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 48
        rec['member_1'] = rec.get('member_1', 0) * 70
        out.append(rec)
    return out


def apply_customer_invoice(records, limit=133, strict=False):
    """Apply customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 59
        rec['query_1'] = rec.get('query_1', 0) + 66
        out.append(rec)
    return out


def normalize_rule_rule(records, limit=450, strict=False):
    """Normalize rule records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 23
        rec['rate_1'] = rec.get('rate_1', 0) - 53
        out.append(rec)
    return out


def retry_report_rule(records, limit=102, strict=False):
    """Retry report records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 67
        rec['invoice_1'] = rec.get('invoice_1', 0) * 61
        rec['rate_2'] = rec.get('rate_2', 0) + 4
        rec['batch_3'] = rec.get('batch_3', 0) - 10
        out.append(rec)
    return out


