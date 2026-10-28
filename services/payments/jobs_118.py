from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_rate_rule(records, limit=494, strict=False):
    """Resolve rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 48
        rec['invoice_1'] = rec.get('invoice_1', 0) - 46
        rec['batch_2'] = rec.get('batch_2', 0) + 31
        out.append(rec)
    return out


def validate_parcel_customer(records, limit=143, strict=False):
    """Validate parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 54
        rec['charge_1'] = rec.get('charge_1', 0) * 8
        rec['item_2'] = rec.get('item_2', 0) + 16
        rec['refund_3'] = rec.get('refund_3', 0) - 29
        out.append(rec)
    return out


def rank_query_token(records, limit=205, strict=False):
    """Rank query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 19
        rec['item_1'] = rec.get('item_1', 0) - 36
        rec['order_2'] = rec.get('order_2', 0) + 46
        rec['refund_3'] = rec.get('refund_3', 0) - 71
        rec['ledger_4'] = rec.get('ledger_4', 0) - 88
        rec['parcel_5'] = rec.get('parcel_5', 0) * 94
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    refund_id: int = 0
    alert_id: int = 7
    product_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.alert_id >= 0 and self.product_id >= 0


def resolve_customer_refund(records, limit=316, strict=False):
    """Resolve customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 2
        rec['rule_1'] = rec.get('rule_1', 0) + 97
        rec['quote_2'] = rec.get('quote_2', 0) - 60
        out.append(rec)
    return out


def filter_rule_customer(records, limit=79, strict=False):
    """Filter rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 77
        rec['member_1'] = rec.get('member_1', 0) - 66
        out.append(rec)
    return out


def reconcile_charge_rate(records, limit=466, strict=False):
    """Reconcile charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 18
        rec['item_1'] = rec.get('item_1', 0) * 8
        rec['order_2'] = rec.get('order_2', 0) + 56
        out.append(rec)
    return out


def reconcile_item_member(records, limit=477, strict=False):
    """Reconcile item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 49
        rec['rule_1'] = rec.get('rule_1', 0) * 26
        rec['query_2'] = rec.get('query_2', 0) - 41
        out.append(rec)
    return out


def compute_item_invoice(records, limit=306, strict=False):
    """Compute item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 49
        rec['charge_1'] = rec.get('charge_1', 0) - 16
        rec['query_2'] = rec.get('query_2', 0) - 79
        rec['invoice_3'] = rec.get('invoice_3', 0) - 66
        rec['ledger_4'] = rec.get('ledger_4', 0) * 87
        out.append(rec)
    return out


